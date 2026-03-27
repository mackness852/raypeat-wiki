# Ray Peat Plugin - Enrichment Report (2026-03-26)

## Audit Summary

**Skills:** 7 (5 Decision, 1 Tutor, 1 Router)
**Framework articles before audit:** 0
**Framework articles after audit:** 2
**Orphan articles found:** 0 (the entity graph and by-entity index are both referenced by ask-ray-peat and deep-dive)
**Blood panel knowledge files:** 43 (38 marker profiles + 5 reference files) - all wired to blood-panel-analyzer SKILL.md

## Structural Finding

The Ray Peat plugin had the richest knowledge base of any plugin (entity graph, 38 marker profiles, 21 metabolic threads, 1,023 source-grounded claims) but ZERO framework articles. Every other Tier 1 plugin has 15-62 framework articles. This is the single biggest quality gap in the Ray Peat plugin.

The gap matters because Peat's framework constantly contradicts mainstream medicine. Without structured tools to help users navigate that contradiction, every skill defaults to "Peat says X, mainstream says Y, trust Peat." That is not coaching - it is authority substitution (the exact thing Peat opposed).

## Enrichment: Two New Framework Articles

### 1. Protocol Evaluation Framework (`references/frameworks/protocol-evaluation-framework.md`)

**Source:** Huberman Lab's supplement-stack-evaluator evidence methodology.

**What it does:** Grades any Peat protocol on five dimensions:
1. Mechanism clarity (cellular/molecular basis)
2. Dose-response specificity (exact mg, form, timing)
3. Study quality (RCT vs. mechanism vs. clinical observation)
4. Risk-benefit profile (contraindications and populations at risk)
5. Reproducibility (do others get similar results?)

**Why it matters:** Peat's protocols vary enormously in evidence quality. The raw carrot salad is very low risk with plausible mechanism. Thyroid hormone supplementation is high risk requiring medical supervision. The protocol evaluation framework gives each recommendation an honest evidence grade instead of treating all Peat protocols as equally supported.

**Wired to:** ask-ray-peat (router), metabolic-foundation

### 2. Truth Type Classifier for Health Claims (`references/frameworks/truth-type-classifier-for-health-claims.md`)

**Source:** Balaji Srinivasan's Five Truth Types taxonomy.

**What it does:** Classifies health claims by truth type (scientific, political, economic, technical) before evaluating them. Reveals that the Peat-vs-mainstream disagreement is usually a conflict between Scientific Truth (Peat's mechanism research) and Political Truth (institutional consensus).

**Why it matters:** Users who encounter the plugin inevitably ask "why does my doctor disagree?" Without this framework, the answer is "Peat is right and they are wrong" (unhelpful) or "opinions differ" (weak). With the framework, the answer is structural: "Your doctor is operating from institutional consensus. Peat was operating from primary research on cellular metabolism. These are different verification systems that can reach different conclusions from the same biology." This respects both positions while giving the user a tool to think for themselves.

**Wired to:** ask-ray-peat (router), deep-dive

## What Was NOT Done

- Full decomposition pass for remaining framework articles (30-40 per the project CLAUDE.md). The two articles created address the cross-pollination enrichment requested. A full framework extraction from the 504 transcripts and 236 wiki articles would produce 20-40 additional framework articles on PUFA science, bioenergetics, the serotonin model, estrogen/progesterone dynamics, endotoxin, and specific food/substance mechanisms.
- No new skills were needed. The orphan issue in Ray Peat was not about unreferenced articles (there were none to orphan) but about the absence of framework articles entirely.
