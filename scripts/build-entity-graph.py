#!/usr/bin/env python3
"""
Build an entity graph traversal index from Ray Peat wiki articles.

Scans markdown files with Obsidian-style [[wikilinks]], extracts frontmatter,
and builds a JSON graph with nodes, edges, and bidirectional adjacency lists.

Usage:
    python build-entity-graph.py
"""

import json
import os
import re
import yaml
from collections import defaultdict
from pathlib import Path

# --- Configuration ---
# Paths are relative to the repository root; run this script from there:
#     python scripts/build-entity-graph.py
# File paths stored in the graph are therefore repo-relative and portable.
BASE = Path(".")
SCAN_DIRS = [
    BASE / "knowledge-base" / "wiki",
]
OUTPUT_JSON = BASE / "references" / "entity-graph.json"
OUTPUT_MD = BASE / "references" / "indexes" / "by-entity.md"

# Wikilink pattern: [[target]] or [[target|display text]]
WIKILINK_RE = re.compile(r"\[\[([^\]|]+?)(?:\|[^\]]+?)?\]\]")

# YAML frontmatter
FRONTMATTER_RE = re.compile(r"^---\s*\n(.*?)\n---", re.DOTALL)


def parse_frontmatter(content: str) -> dict:
    """Extract YAML frontmatter from markdown content."""
    match = FRONTMATTER_RE.match(content)
    if not match:
        return {}
    try:
        return yaml.safe_load(match.group(1)) or {}
    except yaml.YAMLError:
        return {}


def extract_wikilinks(content: str) -> list[str]:
    """Extract all wikilink targets from markdown content."""
    # Strip frontmatter before extracting links
    content_body = FRONTMATTER_RE.sub("", content, count=1)
    return WIKILINK_RE.findall(content_body)


def normalize_entity(name: str) -> str:
    """Normalize an entity name for consistent matching.

    Converts to lowercase, strips whitespace. Preserves hyphens and spaces
    as-is since wiki articles use both conventions.
    """
    return name.strip().lower()


def slug_from_path(filepath: Path, scan_dir: Path) -> str:
    """Derive an entity slug from the file path relative to scan root."""
    rel = filepath.relative_to(scan_dir)
    return rel.stem  # filename without .md


def scan_files(scan_dirs: list[Path]) -> list[dict]:
    """Scan all markdown files and extract metadata + links."""
    articles = []
    for scan_dir in scan_dirs:
        if not scan_dir.exists():
            print(f"  Warning: {scan_dir} does not exist, skipping")
            continue
        for md_file in sorted(scan_dir.rglob("*.md")):
            content = md_file.read_text(encoding="utf-8", errors="replace")
            fm = parse_frontmatter(content)
            links = extract_wikilinks(content)

            # Skip non-article files (pipeline docs, specs, etc.)
            if not fm.get("title") and not fm.get("category"):
                # Check if it's a meta/pipeline file
                fname = md_file.name.upper()
                if any(kw in fname for kw in ["PIPELINE", "SPEC", "EXECUTION", "COORDINATION", "STYLE-GUIDE", "MASTER", "ENTITY-MAP", "INDEX"]):
                    continue

            title = fm.get("title", md_file.stem)
            category = fm.get("category", "uncategorized")
            mentions = fm.get("mentions", 0)
            aliases = fm.get("aliases", []) or []

            articles.append({
                "file_path": str(md_file),
                "title": title,
                "category": category,
                "mentions": mentions,
                "aliases": aliases,
                "links": links,
                "slug": md_file.stem,
            })
    return articles


def build_graph(articles: list[dict]) -> dict:
    """Build the entity graph from scanned articles."""

    # Build a lookup: normalized name -> article info
    # Also track aliases
    name_to_node_id = {}  # normalized name -> canonical node id
    nodes = {}            # node_id -> node data

    # First pass: register all articles as nodes
    for art in articles:
        norm = normalize_entity(art["title"])
        node_id = norm

        if node_id not in nodes:
            nodes[node_id] = {
                "id": node_id,
                "title": art["title"],
                "category": art["category"],
                "file_path": art["file_path"],
                "mention_count": art["mentions"],
                "has_article": True,
            }
        else:
            # Merge: prefer the one with more info or from app/public/wiki
            existing = nodes[node_id]
            if "app/public/wiki" in art["file_path"] and "app/public/wiki" not in existing["file_path"]:
                existing["file_path"] = art["file_path"]
                existing["title"] = art["title"]
                existing["category"] = art["category"]
                if art["mentions"]:
                    existing["mention_count"] = art["mentions"]

        name_to_node_id[norm] = node_id
        # Register aliases
        for alias in art.get("aliases", []):
            name_to_node_id[normalize_entity(alias)] = node_id
        # Also register slug
        name_to_node_id[normalize_entity(art["slug"])] = node_id

    # Second pass: collect edges from wikilinks
    edges = []
    edge_set = set()
    adjacency = defaultdict(lambda: {"links_to": set(), "linked_from": set()})

    for art in articles:
        source_id = normalize_entity(art["title"])

        for link_target in art["links"]:
            target_norm = normalize_entity(link_target)

            # Resolve through alias map
            target_id = name_to_node_id.get(target_norm, target_norm)

            # Create stub node if target doesn't exist
            if target_id not in nodes:
                nodes[target_id] = {
                    "id": target_id,
                    "title": link_target.strip(),
                    "category": "unresolved",
                    "file_path": None,
                    "mention_count": 0,
                    "has_article": False,
                }

            # Add edge (deduplicate per source->target pair)
            edge_key = (source_id, target_id)
            if edge_key not in edge_set and source_id != target_id:
                edge_set.add(edge_key)
                edges.append({
                    "source": source_id,
                    "target": target_id,
                })
                adjacency[source_id]["links_to"].add(target_id)
                adjacency[target_id]["linked_from"].add(source_id)

    # Convert sets to sorted lists for JSON serialization
    adjacency_json = {}
    for node_id in nodes:
        adjacency_json[node_id] = {
            "links_to": sorted(adjacency[node_id]["links_to"]),
            "linked_from": sorted(adjacency[node_id]["linked_from"]),
        }

    # Compute degree for each node
    for node_id, node in nodes.items():
        adj = adjacency_json.get(node_id, {"links_to": [], "linked_from": []})
        node["out_degree"] = len(adj["links_to"])
        node["in_degree"] = len(adj["linked_from"])
        node["total_degree"] = node["out_degree"] + node["in_degree"]

    return {
        "metadata": {
            "total_nodes": len(nodes),
            "total_edges": len(edges),
            "articles_scanned": len(articles),
            "scan_dirs": [str(d) for d in SCAN_DIRS],
        },
        "nodes": nodes,
        "edges": edges,
        "adjacency": adjacency_json,
    }


def write_json(graph: dict, path: Path):
    """Write the graph to JSON."""
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(graph, f, indent=2, ensure_ascii=False)
    print(f"  Written: {path} ({path.stat().st_size / 1024:.1f} KB)")


def write_markdown_index(graph: dict, path: Path):
    """Write a human-readable markdown index."""
    path.parent.mkdir(parents=True, exist_ok=True)

    nodes = graph["nodes"]
    adjacency = graph["adjacency"]

    # Sort by total degree descending, then alphabetically
    sorted_nodes = sorted(
        nodes.values(),
        key=lambda n: (-n["total_degree"], n["title"].lower())
    )

    lines = [
        "# Ray Peat Wiki — Entity Graph Index",
        "",
        f"**Total entities:** {graph['metadata']['total_nodes']}  ",
        f"**Total edges:** {graph['metadata']['total_edges']}  ",
        f"**Articles scanned:** {graph['metadata']['articles_scanned']}",
        "",
        "---",
        "",
    ]

    # Group by category
    by_category = defaultdict(list)
    for node in sorted_nodes:
        by_category[node["category"]].append(node)

    for category in sorted(by_category.keys()):
        cat_nodes = by_category[category]
        lines.append(f"## {category}")
        lines.append("")

        for node in cat_nodes:
            node_id = node["id"]
            adj = adjacency.get(node_id, {"links_to": [], "linked_from": []})

            degree_str = f"(out:{node['out_degree']} in:{node['in_degree']})"
            article_marker = "" if node["has_article"] else " [stub]"
            lines.append(f"### {node['title']}{article_marker} {degree_str}")

            if node.get("mention_count"):
                lines.append(f"- Mentions: {node['mention_count']}")

            if adj["links_to"]:
                links_to_str = ", ".join(f"[[{nodes[t]['title']}]]" for t in adj["links_to"] if t in nodes)
                lines.append(f"- Links to: {links_to_str}")

            if adj["linked_from"]:
                linked_from_str = ", ".join(f"[[{nodes[t]['title']}]]" for t in adj["linked_from"] if t in nodes)
                lines.append(f"- Linked from: {linked_from_str}")

            lines.append("")

    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))
    print(f"  Written: {path} ({path.stat().st_size / 1024:.1f} KB)")


def report(graph: dict):
    """Print summary statistics."""
    nodes = graph["nodes"]
    meta = graph["metadata"]

    print(f"\n{'='*60}")
    print(f"ENTITY GRAPH SUMMARY")
    print(f"{'='*60}")
    print(f"  Articles scanned:  {meta['articles_scanned']}")
    print(f"  Total nodes:       {meta['total_nodes']}")
    print(f"  Total edges:       {meta['total_edges']}")

    # Top 20 by degree
    top = sorted(nodes.values(), key=lambda n: -n["total_degree"])[:20]
    print(f"\n  TOP 20 MOST-CONNECTED ENTITIES:")
    print(f"  {'Entity':<35} {'Category':<25} {'Out':>4} {'In':>4} {'Total':>6}")
    print(f"  {'-'*35} {'-'*25} {'-'*4} {'-'*4} {'-'*6}")
    for n in top:
        title = n["title"][:34]
        cat = n["category"][:24]
        print(f"  {title:<35} {cat:<25} {n['out_degree']:>4} {n['in_degree']:>4} {n['total_degree']:>6}")

    # Orphans (degree 0)
    orphans = [n for n in nodes.values() if n["total_degree"] == 0]
    print(f"\n  ORPHAN NODES (no connections): {len(orphans)}")
    for n in sorted(orphans, key=lambda x: x["title"].lower()):
        marker = "" if n["has_article"] else " [stub]"
        print(f"    - {n['title']}{marker} ({n['category']})")

    # Unresolved stubs
    stubs = [n for n in nodes.values() if not n["has_article"]]
    print(f"\n  UNRESOLVED STUBS (linked but no article): {len(stubs)}")
    stub_top = sorted(stubs, key=lambda n: -n["in_degree"])[:20]
    for n in stub_top:
        print(f"    - {n['title']} (linked from {n['in_degree']} articles)")

    print(f"{'='*60}\n")


def main():
    print("Building Ray Peat entity graph...")
    print(f"  Scanning: {[str(d) for d in SCAN_DIRS]}")

    articles = scan_files(SCAN_DIRS)
    print(f"  Found {len(articles)} articles")

    graph = build_graph(articles)

    write_json(graph, OUTPUT_JSON)
    write_markdown_index(graph, OUTPUT_MD)
    report(graph)


if __name__ == "__main__":
    main()
