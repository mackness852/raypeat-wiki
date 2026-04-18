#!/usr/bin/env python3
"""
Split Ray Peat article batch files into individual article files with YAML frontmatter.
"""

import os
import re
import sys
from pathlib import Path

ARTICLES_DIR = Path("/Users/charliedeist/Root/Creative Intelligence Agency/skill-stack/wiki/Ray Peat/sources/articles")
BATCHES_DIR = ARTICLES_DIR / "_batches"


def slugify(title: str) -> str:
    """Convert a title to a kebab-case slug."""
    slug = title.lower()
    slug = re.sub(r"[^a-z0-9\s-]", " ", slug)
    slug = re.sub(r"\s+", "-", slug.strip())
    slug = re.sub(r"-+", "-", slug)
    slug = slug.strip("-")
    return slug


def clean_title(raw: str) -> str:
    """Clean up a raw title string."""
    title = re.sub(r"\*+", "", raw)
    title = re.sub(r"^>\s*", "", title)    # strip blockquote markers
    title = re.sub(r"^#+\s*", "", title)   # strip markdown headers
    title = title.strip()
    title = re.sub(r"\s+", " ", title)
    return title


def looks_like_title(s: str) -> bool:
    """Heuristic: is this string a plausible article title?"""
    if not s or len(s) < 4:
        return False
    if len(s) > 250:
        return False
    # Skip navigation junk
    if re.match(r"^\^{3}", s):
        return False
    # Skip separator lines
    if re.match(r"^[=\-]{3,}$", s):
        return False
    # Skip blockquote-only lines (just ">")
    if re.match(r"^>+\s*$", s):
        return False
    # Skip pure markdown header markers
    if re.match(r"^#+\s*$", s):
        return False
    # Skip copyright lines
    if s.lower().startswith("© ray peat") or s.lower().startswith("copyright"):
        return False
    return True


def extract_title_from_lines(lines: list[str], start: int = 0, limit: int = 50) -> tuple[str, int]:
    """
    Scan lines starting at `start` to find the article title.
    Returns (title, line_index_after_title).

    Handles patterns:
    1. "**A R T I C L E  \n  \n  Title**"  — title on next bold line (most common)
    2. "**A R T I C L E Title**"            — title inline
    3. "A R T I C L E Title"               — plain text, title inline
    4. "> **Title**"                        — blockquote bold
    5. "**\nTitle**"                        — multiline bold, title on next line
    6. "**Title continued\nnextline**"      — multiline bold (first line is start of title)
    7. "# Title" after separators          — markdown heading (after blockquote preamble)
    """
    i = start
    end = min(start + limit, len(lines))

    article_header_seen = False

    def skip_junk_line(s: str) -> bool:
        """Return True if this line should be skipped."""
        if not s:
            return True
        if "raypeat.com/images" in s:
            return True
        if re.match(r"^-{3,}$", s):
            return True
        if re.match(r"^={3,}$", s):
            return True
        if re.match(r"^\^{3}", s):
            return True
        return False

    def advance_past_junk(pos):
        """Skip blank/separator lines, return new pos."""
        while pos < end and skip_junk_line(lines[pos].strip()):
            pos += 1
        return pos

    def extract_candidate_from_line(s: str) -> str:
        """Strip markup from a line to get a title candidate."""
        c = re.sub(r"^>\s*", "", s).strip()  # blockquote
        c = re.sub(r"\*+", "", c).strip()     # bold/italic
        c = re.sub(r"^#+\s*", "", c).strip()  # markdown heading
        return c

    # ---- No-image-marker case: look for title at start ----
    # For batch-01 style: title starts with "**" at very top (after batch header stripped)
    # The title may span two lines: "**Word word word\ncontinued**"
    # Strategy: peek at first few non-blank lines before searching for A R T I C L E

    # Look for first non-junk line
    first_idx = advance_past_junk(i)

    # ---- Main scan loop ----
    i = start
    while i < end:
        raw = lines[i]
        stripped = raw.strip()
        i += 1

        if skip_junk_line(stripped):
            continue

        # ---- Detect "A R T I C L E" header ----
        article_re = re.compile(r'(?:\*\*|>?\s*\*\*)?A\s+R\s+T\s+I\s+C\s+L\s+E\b', re.IGNORECASE)
        if article_re.search(stripped):
            article_header_seen = True
            # Extract anything after "A R T I C L E" on same line
            after = article_re.sub("", stripped)
            after = after.strip("*").strip()

            if after and looks_like_title(after):
                return clean_title(after), i

            # Title is on subsequent line(s)
            # Skip blank lines, then look at next non-blank line
            j = i
            while j < end and skip_junk_line(lines[j].strip()):
                j += 1

            if j >= end:
                return "Untitled", i

            next_line = lines[j].strip()
            j += 1

            # Handle "**" or "> **" or "> ## **" (opening bold on its own line) — title is on next line
            # Strip blockquote marker and markdown heading markers first for the check
            next_line_stripped_bq = re.sub(r"^>\s*", "", next_line).strip()
            next_line_stripped_heading = re.sub(r"^#+\s*", "", next_line_stripped_bq).strip()
            if re.match(r"^\*+\s*$", next_line_stripped_bq) or re.match(r"^\*+\s*$", next_line_stripped_heading):
                # Skip more blanks
                while j < end and skip_junk_line(lines[j].strip()):
                    j += 1
                if j < end:
                    next_line = lines[j].strip()
                    j += 1

            candidate = extract_candidate_from_line(next_line)

            # If it's a markdown heading like "# Prostate Cancer", that IS the title
            if re.match(r"^#+\s+\S", next_line):
                heading = re.sub(r"^#+\s*", "", next_line).strip()
                if looks_like_title(heading):
                    return clean_title(heading), j

            # If candidate starts with a quotation mark, it's likely a citation block,
            # not a title. Look for a markdown heading nearby.
            candidate_is_citation = candidate.startswith('"') or candidate.startswith('\u201c')

            # If candidate looks like a title (and is not a citation), use it
            if looks_like_title(candidate) and not candidate_is_citation:
                return clean_title(candidate), j

            # Look for the FIRST markdown heading within the next 50 lines
            # (handles "Prostate Cancer" pattern where title follows a blockquote citation)
            for k in range(j, min(j + 50, len(lines))):
                test = lines[k].strip()
                if re.match(r"^#+\s+\S", test):
                    heading = re.sub(r"^#+\s*", "", test).strip()
                    if looks_like_title(heading):
                        return clean_title(heading), k + 1

            # Fall back to the candidate we have (even if citation-like)
            if candidate:
                return clean_title(candidate), j

            return "Untitled", j

        # ---- Before A R T I C L E: handle articles with no A R T I C L E header ----
        # These start with a bold title directly (like batch-01 and batch-09 Tryptophan)
        if not article_header_seen:
            # Pattern: "**Title**" (complete bold on one line)
            m = re.match(r"^\*\*(.+?)\*\*\s*$", stripped)
            if m:
                candidate = m.group(1).strip()
                if looks_like_title(candidate):
                    return clean_title(candidate), i

            # Pattern: "**" alone or "**\n" — bold opens, title on next non-blank line
            if re.match(r"^\*\*\s*$", stripped):
                j = advance_past_junk(i)
                if j < end:
                    next_candidate = extract_candidate_from_line(lines[j].strip())
                    if looks_like_title(next_candidate):
                        return clean_title(next_candidate), j + 1

            # Pattern: "**Title words (no closing on this line)" — multiline bold
            # Check if this looks like a TITLE line (not a long paragraph or citation)
            m = re.match(r"^\*\*(.+)", stripped)
            if m:
                candidate_part = m.group(1).strip()
                # Skip if this is a long quote/paragraph
                if len(candidate_part) < 120 and not candidate_part.startswith('"'):
                    # Look at next line — if it ends the bold, combine
                    j = i
                    while j < end and not lines[j].strip():
                        j += 1
                    if j < end:
                        next_s = lines[j].strip()
                        # If next line ends with "**" it's part of the title
                        if next_s.endswith("**"):
                            combined = candidate_part + " " + next_s.rstrip("*").strip()
                            return clean_title(combined), j + 1
                        # Otherwise the first line fragment IS the title
                        return clean_title(candidate_part), i

            # Pattern: "> **Title**"
            m = re.match(r"^>\s*\*\*(.+?)\*\*\s*$", stripped)
            if m:
                candidate = m.group(1).strip()
                if looks_like_title(candidate):
                    return clean_title(candidate), i

    return "Untitled", end


def find_article_boundaries(text: str) -> list[int]:
    """
    Find the character positions where new articles begin.
    An article begins at:
    1. The image marker: ![](http://raypeat.com/images/rp3.gif)
    2. A "\n---\n" followed by "A R T I C L E" (without an image marker nearby)
    """
    boundaries = []

    # Pattern 1: image marker
    for m in re.finditer(r'!\[\]\(http://raypeat\.com/images/rp3\.gif\)', text):
        boundaries.append(m.start())

    # Pattern 2: \n---\n or "---\n" followed (within a few lines) by "A R T I C L E"
    # These are articles that don't have the image marker
    for m in re.finditer(r'\n---\n+A\s+R\s+T\s+I\s+C\s+L\s+E\b', text):
        pos = m.start() + 1  # start at the newline before ---
        already = any(abs(b - pos) < 300 for b in boundaries)
        if not already:
            boundaries.append(pos)

    boundaries.sort()
    return boundaries


def parse_chunk(chunk: str) -> tuple[str, str]:
    """
    Parse a raw article chunk (from image marker onward).
    Returns (title, cleaned_body).
    """
    lines = chunk.split("\n")
    title, title_end_line = extract_title_from_lines(lines)

    # Body is everything after the title
    body_lines = lines[title_end_line:]

    # Clean leading separators and blank lines from body
    while body_lines and (
        not body_lines[0].strip()
        or re.match(r"^[=\-]{3,}$", body_lines[0].strip())
        or body_lines[0].strip() == "---"
    ):
        body_lines.pop(0)

    body = "\n".join(body_lines)

    # Strip trailing navigation artifacts
    body = re.sub(r'\n+\^\^\^\s*Top\s*\^\^\^.*$', '', body, flags=re.DOTALL)
    body = re.sub(r'\n+©\s*Ray\s*Peat[^\n]*\s*$', '', body)

    return title, body.rstrip()


def split_batch(filepath: Path) -> list[dict]:
    """Split a batch file into individual article dicts."""
    batch_name = filepath.stem
    text = filepath.read_text(encoding="utf-8")

    boundaries = find_article_boundaries(text)

    articles = []

    if not boundaries:
        # Single article (or no image markers found) — treat entire file as one article
        # Strip the batch header line and the "---" under it
        content = re.sub(r'^#[^\n]*\n+', '', text, count=1).strip()
        content = re.sub(r'^---+\s*\n+', '', content, count=1).strip()
        title, body = parse_chunk(content)
        if body.strip():
            articles.append({"title": title, "content": body, "batch_source": batch_name})
        return articles

    # Check pre-boundary content (first article may not have image marker)
    pre = text[:boundaries[0]]
    # Strip batch header
    pre_stripped = re.sub(r'^#[^\n]*\n+', '', pre).strip()
    pre_stripped = re.sub(r'^---+\s*\n*', '', pre_stripped).strip()
    pre_stripped = re.sub(r'\n\^\^\^\s*Top\s*\^\^\^.*$', '', pre_stripped, flags=re.DOTALL).strip()

    if len(pre_stripped) > 400:
        title, body = parse_chunk(pre_stripped)
        if body.strip() and title != "Untitled":
            articles.insert(0, {"title": title, "content": body, "batch_source": batch_name})
        elif body.strip():
            # Still include if has content, even if title heuristic failed
            articles.insert(0, {"title": title, "content": body, "batch_source": batch_name})

    # Process each article chunk
    for i, start in enumerate(boundaries):
        end = boundaries[i + 1] if i + 1 < len(boundaries) else len(text)
        chunk = text[start:end]
        title, body = parse_chunk(chunk)

        if body.strip():
            articles.append({"title": title, "content": body, "batch_source": batch_name})

    return articles


def write_article(article: dict, slug_counts: dict) -> tuple[str, Path]:
    """Write an article file. Returns (slug, filepath)."""
    raw_slug = slugify(article["title"])

    if not raw_slug:
        raw_slug = "untitled"

    if raw_slug in slug_counts:
        slug_counts[raw_slug] += 1
        slug = f"{raw_slug}-{slug_counts[raw_slug]}"
    else:
        slug_counts[raw_slug] = 1
        slug = raw_slug

    # Escape any quotes in title for YAML
    safe_title = article['title'].replace('"', '\\"')

    frontmatter = f"""---
title: "{safe_title}"
author: "Ray Peat"
publication: "raypeat.com"
type: "article"
slug: {slug}
source: "raypeat.com"
batch_source: "{article['batch_source']}"
---

"""

    filepath = ARTICLES_DIR / f"{slug}.md"
    filepath.write_text(frontmatter + article["content"], encoding="utf-8")
    return slug, filepath


def main():
    batch_files = sorted(ARTICLES_DIR.glob("articles-batch-*.md"))

    if not batch_files:
        print("No batch files found.")
        sys.exit(1)

    print(f"Found {len(batch_files)} batch files.\n")

    all_articles = []
    for bf in batch_files:
        print(f"Processing {bf.name}...")
        articles = split_batch(bf)
        print(f"  {len(articles)} articles:")
        for a in articles:
            print(f"    [{a['title'][:60]}]")
        all_articles.extend(articles)

    print(f"\nTotal: {len(all_articles)} articles")
    print("\nWriting files...")

    slug_counts = {}
    created_files = []

    for article in all_articles:
        slug, filepath = write_article(article, slug_counts)
        created_files.append(filepath.name)

    print(f"\n✓ Created {len(created_files)} files:")
    for f in created_files:
        print(f"  {f}")

    return created_files


if __name__ == "__main__":
    main()
