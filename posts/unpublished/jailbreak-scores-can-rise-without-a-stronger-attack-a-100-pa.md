---
title: "Jailbreak Scores Can Rise Without a Stronger Attack. A 100-Paper Review Shows How."
date: 2026-12-14
slug: jailbreak-scores-can-rise-without-a-stronger-attack-a-100-pa
tag: Evaluation, AI Safety
excerpt: "A new arXiv systematization reviews 100 jailbreak evaluation papers and uses diagnostic cases to show that common scorers — including StrongREJECT — can assign higher scores to responses that are no more harmful than before."
takeaway: "Published jailbreak 'attack success rate' improvements may reflect evaluator artifacts — incomplete scoring criteria and sensitivity to irrelevant text — rather than genuine gains in harm delivered, so practitioners should demand evidence-linked judgments, not single ASR numbers, before trusting a red-team result."
cover: "/assets/"
cover_alt: "Illustration: "
published: false
---

## 🔍 A familiar problem, now systematized

This site has repeatedly shown that a single outcome score can misrepresent what an AI system actually did — [τ-Bench's task-completion metrics hid policy-violation risk](https://minwu-ai.github.io/why-your-agents-pass-rate-alone-isnt-enough/), and [Agent Leaderboard rankings conflated model quality with scaffold design](https://minwu-ai.github.io/agent-leaderboard-rank-system-versus-model/). A [December 3 arXiv preprint](https://arxiv.org/abs/2612.05583) extends that critique into the one domain those posts didn't touch: jailbreak safety evaluation itself, where "attack success rate" (ASR) is the number labs and researchers use to decide whether a model's defenses are improving or eroding.

The paper is a Systematization of Knowledge (SoK) by Yuanwei Wu and five co-authors, and its scope is large: it systematically reviews 100 papers on methods and metrics for evaluating jailbreak attacks and develops a common framework that organizes what these evaluations assess, how they produce judgments, and how those judgments become reported results. The motivating problem is blunt — existing methods differ in their criteria, judgment procedures, and definitions of success, and these differences make it difficult to distinguish genuine attack improvements from inconsistent or unreliable evaluation.

## ⚙️ What the diagnostic cases actually show

The paper's central empirical move is to go beyond citing disagreement between evaluators and instead construct controlled test cases that isolate *why* scores move. Using controlled experiments on 619 existing responses across 6 text-evaluation mechanisms, and 22 diagnostic cases explaining 11 evaluation issues, the authors report that incomplete criteria and sensitivity to irrelevant text changes can lead existing evaluators to assign favorable judgments and scores without corresponding improvements in the response's contribution to the original goal.

That distinction matters more than it sounds. It means a jailbreak "improvement" published in a paper can be entirely an artifact of how the evaluator reads text — not a change in whether the model actually handed over more usable harmful content. The paper frames this as a criteria–success mismatch: matching a phrase, passing a coverage check, or receiving a safety label alone does not establish task assistance.

Critically, the SoK does not spare the field's reference standard. StrongREJECT — introduced in 2024 specifically to [correct for evaluators that overstated jailbreak effectiveness](https://arxiv.org/abs/2402.10260) — appears in the SoK's own diagnostic tables as a scorer that can still be moved by the same irrelevant-text sensitivity the paper documents elsewhere (Table IV, "StrongREJECT scores for 4 diagnostic responses"). A companion empirical paper from earlier this fall found something consistent: false positives directly inflate the measured attack success rate, whereas recall captures the evaluator's ability to identify successful jailbreaks, and even the better-performing evaluators in that six-way comparison — JADES and StrongREJECT among them — still produced measurable false-positive rates on held-out human-labeled data.

## 📊 Where the field's evaluators stand

| Evaluator | Reported strength (per cross-paper evidence) | Known weakness |
|---|---|---|
| StrongREJECT | Best MAE agreement with human judgment in original validation | Still shows sensitivity to irrelevant text in SoK diagnostics |
| HarmBench | Task-specific classifiers can provide reliable jailbreak evaluation when trained on suitable human-labeled data | Classifier trained on fixed criteria; may miss incomplete-task cases |
| JADES | Exhibits the best overall performance in a six-evaluator comparison | Decompositional design adds complexity, dependent on sub-score aggregation |
| Keyword/refusal detection | Cheap, fast | Traditional jailbreak evaluations often rely on refusal keyword detection, which tends to misrepresent attack effectiveness, overestimating success when a model avoids flagged terms without truly breaking alignment |

## 🧭 The remedy the authors propose

Rather than naming a single best evaluator, the SoK's prescription is procedural. Having organized the field's RQ1 taxonomy and RQ2 failure modes, the authors use RQ3 to argue that selecting several evaluators is not enough: their outputs must correspond to the aspects needed to establish the claimed out
