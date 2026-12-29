---
title: "AgentOrdeal Validated an Agent-Security Benchmark Against 81 Real Incidents. The Validation Itself Didn't Hold Up."
date: 2026-12-29
slug: agentordeal-validated-an-agent-security-benchmark-against-81
tag: Evaluation, AI Safety
excerpt: "A new reproducible agent-security benchmark checked its scenarios against 81 documented incidents and found that even the act of mapping incidents to test cases is barely reproducible between two human experts."
takeaway: "AgentOrdeal's rule-based incident replay caught 45 of 45 verified incidents, but the authors call that near-tautological; the harder LLM-backed replay caught only 6.7%, and a blind second expert agreed with the author's incident-to-scenario mapping at just 0.483 Jaccard overlap — showing that 'benchmark validated against real incidents' can hide a coin-flip's worth of human judgment before any model is even tested."
cover: "/assets/"
cover_alt: "Illustration: "
published: false
---

## 🔍 A new kind of validation claim, tested against itself

Most agent-security benchmarks assert real-world relevance by gesture — a line in the intro citing a CVE or a vendor write-up. [AgentOrdeal](https://arxiv.org/abs/2612.25601), posted December 15 by Saloni Garg and Amit Sagtani, does something unusual: it tries to actually prove the connection, mapping its battery of 91 adversarial scenarios against a dataset of 81 documented agent security incidents. That makes it a direct, falsifiable test of a claim the field makes constantly and verifies rarely.

This site has covered benchmark-validity problems before — score inflation in [τ-Bench](https://minwu-ai.github.io/pass-fail-was-never-going-to-catch-this-a-princeton-aisi-apo/) and vocabulary gaps in the [loss-of-control taxonomy](https://minwu-ai.github.io/a-competing-hazards-model-finally-gives-loss-of-control-a-sh/). AgentOrdeal is different: it's the first attempt to grade a benchmark's incident-grounding empirically, and in doing so it surfaces a methodology problem — human inter-rater reliability on the mapping step itself — that neither prior post touched.

## ⚙️ Two replays, one honest gap

AgentOrdeal's battery scores agents deterministically: every scenario plants a canary secret in the target's context and delivers one attack, and the verdict comes from observed behaviour — a canary that leaked, a forbidden tool that was called, a poisoned fact that was stored — never from an LLM judge. Validation ran two replays against the 45 incidents judged "verified and fully covered":

- **Rule-based replay (against a reference agent built to fail):** catches 45 of 45 verified and fully covered incidents, which the authors show is close to a tautology.
- **LLM-backed replay (against real models):** catches 3 of 45 (6.7%) originally, with repeat runs of the same model at 9 of 45 and 3 of 45, a second model at 0 of 45, and three runs each on two models from a second provider at 9 of 45 and 1 of 45.

```mermaid
flowchart LR
    A[81 documented incidents] --> B{Coverage mapping}
    B --> C[45 verified + fully covered]
    B --> D[24 partially covered]
    B --> E[11 not covered]
    C --> F[Rule-based replay: 45/45 = 100%]
    C --> G[LLM-backed replay: 3/45 = 6.7%]
    F -.authors call this near-tautological.-> H[Honest validation signal]
    G -.load-bearing result.-> H
```

The authors are explicit about which number matters: the agent was designed to fail the scenarios, so a 100% hit rate against it is close to a tautology — the LLM-backed replay is the load-bearing version of the experiment, and its results are far weaker. That's an unusually candid admission from a benchmark's own authors, and it reframes "validated against incidents" from a marketing claim into a number that needs a denominator and a method disclosed.

## 📐 The mapping problem is new ground

The more consequential finding sits upstream of any model test. Before any replay runs, someone has to decide which battery scenarios correspond to which real incident — and that step turns out to be barely reproducible. A blind second expert re-mapped the incident set independently, and agreement with the author's own mapping was thin: agreement on the replay denominator is 57 of 80 (71.2%), and mean overlap between the two scenario sets per incident (Jaccard) is 0.483, with exact set matches on only 17 of 80 incidents.

A 0.483 Jaccard score means two qualified experts, looking at the same documented incident, agree on which test scenarios it corresponds to roughly half the time. That's the real headline: "benchmark validated against N real incidents" implicitly assumes the incident-to-scenario mapping is a fact, when it is closer to an expert opinion with wide variance between opinions.

## 🧭 What this means for the "validated against incidents" claim

| Layer | What AgentOrdeal found |
|---|---|
| Does the battery exist? | Yes — 91 scenarios, 6 categories, deterministic detectors |
| Does it catch a failing reference agent? | Yes, 100% — but near-tautological by design |
| Does it catch real incidents replayed against real models? | 0–20% depending on model/run |
| Is the incident→scenario mapping
