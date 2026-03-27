# Ask Ray Peat — Metabolic Health Coach

An AI health coach built from 504 episode transcripts and 236 wiki articles spanning Ray Peat's lifetime of work on bioenergetic physiology. Not a supplement list — a metabolic reasoning engine that thinks the way Peat thinks: trace every symptom to its metabolic root, then fix the root.

Dr. Ray Peat (1936-2022) was a biologist whose framework inverts much of mainstream nutritional and endocrine science. Where conventional medicine treats symptoms, Peat traces them to metabolic energy production. Where mainstream demonizes sugar and promotes seed oils, Peat shows that PUFA suppresses thyroid function and glucose is the preferred fuel of healthy cells. This plugin captures the internal logic of his framework — not as alternative medicine, but as a coherent biological model with specific, testable predictions.

## Quick Start

Ask any metabolic health question:
- "I'm always tired — what would Peat say?"
- "Interpret my blood panel through Peat's framework"
- "Why does Peat recommend sugar when everyone else says avoid it?"
- "What should I eat for breakfast to support my thyroid?"
- "Teach me about the serotonin inversion"
- "Build me a protocol — I'm a 35-year-old woman with cold hands and brain fog"

Or use a specific skill directly:

### Decision Skills (You bring your situation, get a metabolic protocol)
- `/ask-ray-peat:metabolic-intake` — Conversational metabolic assessment using Peat's indicators (pulse, temperature, thyroid symptoms)
- `/ask-ray-peat:metabolic-foundation` — Identify and fix your weakest metabolic link
- `/ask-ray-peat:protocol-builder` — Full diet/supplement/lifestyle protocol, branched by sex and age
- `/ask-ray-peat:check-in` — Reassessment using objective metabolic indicators
- `/ask-ray-peat:blood-panel-analyzer` — Interpret blood work through Peat's metabolic framework (38 marker profiles, 21 metabolic threads)

### Tutor Skills (Learn the mechanisms)
- `/ask-ray-peat:deep-dive` — Core mechanisms: serotonin inversion, PUFA/Randle cycle, thyroid, estrogen-progesterone dynamics, endotoxin, CO2/Warburg effect

### Utility
- `/ask-ray-peat:ask-ray-peat` — Router: routes questions to the right skill, searches content, traverses the entity graph

## What's Inside

- **7 interactive skills** — 5 Decision, 1 Tutor, 1 Router
- **236 wiki articles** — organized by category: concepts, conditions, mechanisms, people, substances
- **504 searchable transcripts** — from Ask Your Herb Doctor, Politics and Science, Generative Energy, One Radio Network, East West Healing, and more
- **631-node entity graph** with 4,388 edges — encodes relationships between substances, mechanisms, and conditions as Peat understood them
- **23,833 semantic vectors** — deployed on Railway for deep retrieval
- **Blood panel analyzer** — 38 marker profiles, 21 metabolic threads, ~1,023 source-grounded claims

## Progressive Disclosure

You don't need to read 504 transcripts. The system works in layers:
1. **Ask a question** — Claude routes to the right skill, searches the wiki, or traverses the entity graph
2. **Go deeper** — Claude reads source transcripts for Peat's actual words and reasoning
3. **Go deepest** — Claude runs semantic vector search across the entire corpus for related insights

## The Key Difference: Metabolic Reasoning, Not Supplement Lists

Peat's value is that the "why" drives the "what." Generic AI gives you a supplement list. This plugin gives you the metabolic chain:

| Generic AI Response | Ask Ray Peat Response |
|--------------------|----------------------|
| "Consider magnesium for sleep" | "Poor sleep is often a cortisol problem. Cortisol rises when blood sugar drops overnight. Try 8 oz orange juice with salt before bed to maintain liver glycogen — if that helps, the issue is metabolic, not a magnesium deficiency." |
| "Your cholesterol is high, consider statins" | "Cholesterol rises when thyroid is suppressed — it's a symptom, not a cause. Check TSH, free T3, and resting pulse/temperature. The treatment is thyroid support, not cholesterol-lowering drugs." |
| "Serotonin is the happiness molecule" | "Peat argues the opposite — serotonin is a stress mediator that promotes inflammation, intestinal permeability, and learned helplessness. SSRIs work (when they do) despite raising serotonin, not because of it." |
| "Avoid sugar, eat healthy fats" | "Sucrose supports liver glycogen, lowers cortisol, and provides substrate for T4-to-T3 conversion. Seed oils (PUFA) suppress thyroid by blocking hormone transport and accumulate in tissues for 4+ years. The dietary priority order: eliminate PUFA first, then ensure adequate sugar and protein." |
| "Take fish oil for inflammation" | "Fish oil is highly unsaturated — it peroxidizes faster than seed oils. Peat recommends aspirin (inhibits prostaglandin synthesis from PUFA), vitamin E (chain-breaking antioxidant), and eliminating the PUFA source rather than adding more." |

## How It's Built

This plugin was built by the [Creative Intelligence Agency](https://creativeintel.agency), decomposing 504 transcripts and 236 wiki articles into a metabolic reasoning engine using Claude Code's archive decomposition pipeline. The blood panel analyzer was built with a 14-agent, 3-wave pipeline that mined ~1,023 claims from the full corpus. Every recommendation traces back to specific interviews, articles, or newsletters — nothing is invented beyond what's in the source material.

Sources: Ray Peat's interviews on Ask Your Herb Doctor (KMUD), Politics and Science, Generative Energy, One Radio Network, East West Healing, and others. Plus his published articles and newsletters.

## Disclaimer

**This plugin presents the framework of Dr. Ray Peat, which frequently and deliberately contradicts standard medical advice.** Peat's recommendations regarding thyroid supplementation, sugar consumption, aspirin use, progesterone, and PUFA avoidance run counter to mainstream dietary guidelines and much of conventional endocrinology.

This is an educational tool, not medical advice. Peat himself always said to work with a knowledgeable doctor, particularly for thyroid and hormone supplementation. Do not adjust thyroid medication, start progesterone, or make major hormonal changes based solely on this plugin. Use it to understand the framework, then work with a practitioner who understands metabolic health.

---

Built by [Creative Intelligence Agency](https://creativeintel.agency). See all plugins at [creativeintel.agency/plugins](https://creativeintel.agency/plugins).
