# Installing Ask Ray Peat

## Prerequisites

- [Claude Code](https://docs.anthropic.com/en/docs/claude-code) installed and working

## Installation

```bash
claude install-plugin github:cdeistopened/raypeat-wiki
```

Or add the plugin directory manually:

```bash
# From your project directory
claude plugin add /path/to/Ray-Peat/plugin
```

Or add it to your `.claude/settings.json`:

```json
{
  "plugins": [
    "/path/to/Ray-Peat/plugin"
  ]
}
```

## First Question to Try

```
Analyze my blood panel results
```

This routes to the Blood Panel Analyzer — the flagship skill with 38 marker profiles and 18 metabolic threads, all grounded in Ray Peat's bioenergetic framework. It reads your lab results through a metabolic lens, connecting markers that mainstream medicine treats separately (e.g., high cholesterol + low T3 + fatigue = thyroid suppression pattern).

## Other Good Starting Questions

- "What does Ray Peat say about thyroid?"
- "Help me understand my metabolic health"
- "What supplements does Ray Peat recommend for energy?"
- "Explain the bioenergetic view of metabolism"
- "I'm always tired — what would Peat look at first?"

## Troubleshooting

- **Skills not showing:** Make sure the plugin path is correct and Claude Code has been restarted
- **Transcripts not found:** The plugin references data in relative paths — ensure the full wiki directory is present
- **Generic answers:** Try invoking a specific skill directly: `/ask-ray-peat:blood-panel-analyzer`

## Learn More

Visit [creativeintel.agency](https://creativeintel.agency) for more Ask [Creator] plugins.
