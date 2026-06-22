# Ask Ray Peat — Metabolic Health Q&A

A single Claude Code skill that answers metabolic and bioenergetic health
questions in the framework of Dr. Ray Peat, grounded in a knowledge base of his
published writings and broadcast interviews. Not a supplement list — a metabolic
reasoning engine that thinks the way Peat thought: trace every symptom to its
metabolic root, then address the root.

Dr. Ray Peat (1936-2022) was a biologist whose framework inverts much of
mainstream nutritional and endocrine science. Where conventional medicine treats
symptoms, Peat traced them to metabolic energy production. Where mainstream
demonizes sugar and promotes seed oils, Peat showed that PUFA suppresses thyroid
function and glucose is the preferred fuel of healthy cells. This skill captures
the internal logic of his framework — not as alternative medicine, but as a
coherent biological model with specific, testable predictions.

## Quick Start

Ask any metabolic health question and the `ask-ray-peat` skill activates:
- "I'm always tired — what would Peat say?"
- "Interpret my blood panel through Peat's framework"
- "Why does Peat recommend sugar when everyone else says avoid it?"
- "What should I eat for breakfast to support my thyroid?"
- "Teach me about the serotonin inversion"
- "What would Peat recommend for cold hands and brain fog?"

See `INSTALL.md` for how to install the skill.

## What's Inside

- **1 skill** — `ask-ray-peat`, a retrieval-and-reasoning skill over the corpus
  (`skills/ask-ray-peat/SKILL.md`).
- **231 wiki articles** (`knowledge-base/wiki/`) — synthesized and organized by
  category: concepts, conditions, mechanisms, people, protocols, substances.
- **253 interview transcripts** (`knowledge-base/transcripts/`) — across 13
  shows including Ask Your Herb Doctor, Politics and Science, Generative Energy,
  One Radio Network, and East West Healing.
- **180 newsletters** (1983–2022), **82 articles**, **243 email Q&A topics**, and
  **48 newspaper letters** (1967–1991) — the primary sources.
- **Entity graph** (`references/entity-graph.json`, 1,149 nodes / 3,978 edges)
  plus a human-readable index (`references/indexes/by-entity.md`) — encodes how
  substances, mechanisms, and conditions relate, for traversal during retrieval.
- **Evaluation frameworks** (`references/frameworks/`) — grade a protocol's
  evidence, and frame Peat-vs-mainstream disagreements.

About 1,038 source documents (~25 MB) in total. Retrieval is local file search
(Grep / Glob / Read) — there is no external service or vector database.

## Progressive Disclosure

You don't need to read everything. The skill works in layers:
1. **Ask a question** — the skill searches the wiki and traverses the entity
   index for the relevant topic.
2. **Go deeper** — it reads the source transcripts and newsletters for Peat's
   actual words and reasoning.
3. **Cite and reason** — it answers by tracing the metabolic chain and pointing
   back to specific source files.

## The Key Difference: Metabolic Reasoning, Not Supplement Lists

Peat's value is that the "why" drives the "what." Generic AI gives you a
supplement list. This skill gives you the metabolic chain:

| Generic AI Response | Ask Ray Peat Response |
|--------------------|----------------------|
| "Consider magnesium for sleep" | "Poor sleep is often a cortisol problem. Cortisol rises when blood sugar drops overnight. Try 8 oz orange juice with salt before bed to maintain liver glycogen — if that helps, the issue is metabolic, not a magnesium deficiency." |
| "Your cholesterol is high, consider statins" | "Cholesterol rises when thyroid is suppressed — it's a symptom, not a cause. Check TSH, free T3, and resting pulse/temperature. The treatment is thyroid support, not cholesterol-lowering drugs." |
| "Serotonin is the happiness molecule" | "Peat argues the opposite — serotonin is a stress mediator that promotes inflammation, intestinal permeability, and learned helplessness. SSRIs work (when they do) despite raising serotonin, not because of it." |
| "Avoid sugar, eat healthy fats" | "Sucrose supports liver glycogen, lowers cortisol, and provides substrate for T4-to-T3 conversion. Seed oils (PUFA) suppress thyroid by blocking hormone transport and accumulate in tissues for 4+ years. The dietary priority order: eliminate PUFA first, then ensure adequate sugar and protein." |
| "Take fish oil for inflammation" | "Fish oil is highly unsaturated — it peroxidizes faster than seed oils. Peat recommends aspirin (inhibits prostaglandin synthesis from PUFA), vitamin E (chain-breaking antioxidant), and eliminating the PUFA source rather than adding more." |

## How It's Built

The knowledge base was assembled from Ray Peat's public writings and broadcast
interviews. The entity graph is generated from the wiki by
`scripts/build-entity-graph.py` (run from the repo root). Every answer the skill
gives traces back to specific interviews, articles, or newsletters in
`knowledge-base/` — nothing is invented beyond the source material.

Sources: Ray Peat's interviews on Ask Your Herb Doctor (KMUD), Politics and
Science, Generative Energy, One Radio Network, East West Healing, and others,
plus his published articles and newsletters. See `knowledge-base/README.md` for
provenance and attribution.

## Disclaimer

**This skill presents the framework of Dr. Ray Peat, which frequently and
deliberately contradicts standard medical advice.** Peat's recommendations
regarding thyroid supplementation, sugar consumption, aspirin use, progesterone,
and PUFA avoidance run counter to mainstream dietary guidelines and much of
conventional endocrinology.

This is an educational tool, not medical advice. Peat himself always said to work
with a knowledgeable doctor, particularly for thyroid and hormone
supplementation. Do not adjust thyroid medication, start progesterone, or make
major hormonal changes based solely on this skill. Use it to understand the
framework, then work with a practitioner who understands metabolic health.

---

Built by [Creative Intelligence Agency](https://creativeintel.agency).
