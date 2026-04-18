# Ray Peat Knowledge Base

An open archive of Dr. Ray Peat's published writings and publicly broadcast interviews, organized for research, reference, and use with the `ask-ray-peat` Claude Code plugin in this repo.

Dr. Raymond Peat (1936–2022) was a biologist whose framework on bioenergetic physiology, thyroid function, PUFA, estrogen, and cellular energy has influenced a generation of researchers and clinicians. His newsletters, articles, and interviews are the primary sources behind every skill in this plugin — this directory makes those sources directly browsable.

## Contents

| Folder | Count | What it is |
|--------|------:|------------|
| `newsletters/` | 179 | Ray Peat Newsletter articles (1983–2022), markdown, sourced via `ibuybooks/bioenergetic_wiki` |
| `articles/` | 83 | Articles from raypeat.com and related publications |
| `newspaper-letters/` | 47 | Letters to the editor (1967–1991), originally LaTeX, via `ibuybooks/peat-collected-works` |
| `emails/` | 243 | Public email Q&A topics, compiled by topic |
| `transcripts/` | 253 | Polished transcripts of public radio/podcast interviews across 14 shows |
| `wiki/` | 231 | Wiki articles generated from the corpus (`articles/`, `concepts/`, `conditions/`, `mechanisms/`, `people/`, `practices/`, `protocols/`, `substances/`) |

Total: ~1,038 files, ~24MB.

## What's NOT here

- **Books.** *Generative Energy* and *Mind and Tissue* remain in print and are excluded from this archive. Purchase them at raypeat.com or used-book channels.
- **Raw OCR / processing artifacts.** Pipeline intermediates, master dedup tables, and 300MB+ source scans live in private working repos.
- **Book drafts.** Any derivative work ("The Ray Peat Diet," the EncycloPEATia project) is a separate, private manuscript.

## Attribution and Use

Dr. Peat published his newsletter freely and encouraged wide circulation of his ideas. The content here is reproduced from sources that were already public — primary among them:

- `ibuybooks/bioenergetic_wiki` — Peat newsletters + podcast transcripts
- `ibuybooks/peat-collected-works` — newspaper letters
- `marcuswhybrow/ray-peat-rodeo` — metadata reference
- raypeat.com — articles

This archive is provided as-is for educational and research use. Dr. Peat's writings are his own work; this repository does not claim ownership or license authority over his words. If a rights-holder objects to any specific inclusion, open an issue and the material will be removed.

## Relationship to the plugin

The plugin at the repo root (`../`) uses this knowledge base as its reasoning substrate. Skills like `metabolic-intake`, `protocol-builder`, and `blood-panel-analyzer` cite and traverse this content; the `deep-dive` tutor pulls canonical passages from `newsletters/` and `articles/`.

If you're using Claude Code, install the plugin and the LLM will navigate this directory for you. If you're just reading, start with the newsletters — that's the most direct Peat.
