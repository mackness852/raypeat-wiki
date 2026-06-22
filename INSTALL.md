# Installing Ask Ray Peat

This repository is a single-skill Claude Code plugin: the `ask-ray-peat` skill
plus the knowledge base it reasons over.

## Prerequisites

- [Claude Code](https://docs.anthropic.com/en/docs/claude-code) installed and working

## Installation

Clone the repo, then add it as a plugin from its local path:

```bash
git clone https://github.com/mackness852/raypeat-wiki.git
claude plugin add ./raypeat-wiki
```

The skill loads its knowledge base via paths relative to the repo, so keep the
plugin pointed at the cloned directory (don't move the skill out on its own).

### Alternative: use it as a project skill

If you just want to use it inside the cloned repo, open Claude Code with this
repository as the working directory and copy the skill into place:

```bash
mkdir -p .claude/skills
cp -r skills/ask-ray-peat .claude/skills/
```

Claude Code auto-discovers skills under `.claude/skills/`.

## First Question to Try

```
What would Ray Peat say about high cholesterol and low T3?
```

The skill searches the wiki (e.g.
`knowledge-base/wiki/conditions/hypothyroidism.md`), follows the entity index to
related topics, and answers by tracing the metabolic chain — citing the source
files it used.

## Other Good Starting Questions

- "What does Ray Peat say about thyroid?"
- "Why does Peat recommend sugar?"
- "Explain the bioenergetic view of metabolism"
- "I'm always tired — what would Peat look at first?"
- "Walk me through the serotonin inversion"

## Troubleshooting

- **Skill not showing:** confirm the plugin path is correct and restart Claude
  Code. As a project skill, ensure `.claude/skills/ask-ray-peat/SKILL.md` exists.
- **Generic answers / no citations:** make sure the full `knowledge-base/`
  directory is present — the skill reads it with relative paths.

## Learn More

See `CLAUDE.md` for what's inside, and `knowledge-base/README.md` for source
provenance. Visit [creativeintel.agency](https://creativeintel.agency) for more.
