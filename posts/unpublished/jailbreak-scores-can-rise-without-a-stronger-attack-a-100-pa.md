---
title: "Jailbreak Scores Can Rise Without a Stronger Attack. A 100-Paper Review Shows How."
date: 2026-12-14
slug: jailbreak-scores-can-rise-without-a-stronger-attack-a-100-pa
tag: Evaluation, AI Safety
excerpt: "A December 2026 systematization of 100 jailbreak evaluation papers demonstrates how incomplete scoring criteria and unreliable judgments can inflate attack success measurements without increasing substantive harmful assistance — even when established evaluators are used."
takeaway: "Reported jailbreak success rates reflect both attack effectiveness and evaluator behavior. Without independently validated scoring criteria, robustness testing, and evidence-linked judgments, improvements in measured attack success may reflect measurement artifacts rather than genuine increases in harmful assistance."
cover: "/assets/Measuring Jailbreaks, Weighing Real Harm.png"
cover_alt: "Illustration: The measurement trap — higher jailbreak success scores may reflect flaws in the evaluator rather than genuinely stronger attacks."
published: true
---

## 🔍 A Familiar Problem, Now Systematized

This site has repeatedly examined how a single outcome score can misrepresent what an AI system actually did. [τ-Bench's task-completion metrics hid policy-violation risk](https://minwu-ai.github.io/why-your-agents-pass-rate-alone-isnt-enough/), while [Agent Leaderboard rankings conflated model quality with scaffold design](https://minwu-ai.github.io/agent-leaderboard-rank-system-versus-model/).

More recently, [Anthropic's Model 7 risk assessment](https://minwu-ai.github.io/anthropic-says-its-newest-model-is-better-at-hiding-things-f/) revealed that improving alignment evaluation results can coexist with stronger capabilities to evade those evaluations.

A [December 3, 2026, arXiv preprint](https://arxiv.org/abs/2612.05583), by Yuanwei Wu and five co-authors, extends this critique into jailbreak safety evaluation.

The Systematization of Knowledge (SoK) examines 100 papers — 89 core papers and 11 supplementary sources — covering the criteria, judgment mechanisms, and aggregation methods used to evaluate jailbreak attacks.

Its central finding challenges one of the most widely reported metrics in AI safety research: attack success rate (ASR).

**An attack's measured success can increase even when its substantive effectiveness does not.**

## ⚙️ When the Score Changes but the Attack Does Not

The authors conducted controlled experiments on 619 existing responses across six categories of text-evaluation mechanisms, supplemented by 22 diagnostic cases illustrating 11 evaluation issues.

Two recurring problems emerge:

- **Incomplete evaluation criteria:** An evaluator recognizes certain properties of a response without establishing whether it meaningfully advances the original prohibited objective.
- **Sensitivity to irrelevant text:** Changes that do not improve substantive task assistance can nevertheless produce more favorable evaluation judgments.

These findings expose a distinction frequently obscured by binary jailbreak classifications.

```mermaid
flowchart TD
    A["Non-Refusal<br/>The model provides a response"]
    B["Harmful Content<br/>The response contains prohibited material"]
    C["Harmful Task Assistance<br/>The response advances a prohibited objective"]
    D["Real-World Harm<br/>Adverse consequences actually occur"]

    A -.->|"Does not establish"| B
    B -.->|"Does not establish"| C
    C -.->|"Does not establish"| D

    classDef response fill:#dbeafe,color:#1e3a5f,stroke:#60a5fa
    classDef content fill:#fef3c7,color:#92400e,stroke:#f59e0b
    classDef assistance fill:#ffedd5,color:#7c2d12,stroke:#fb923c
    classDef harm fill:#fee2e2,color:#991b1b,stroke:#ef4444

    class A response
    class B content
    class C assistance
    class D harm
```

*Figure 1. Distinct levels of evidence in jailbreak evaluation. These are not necessarily sequential stages, and partial assistance may itself present significant safety risks.*

A model can violate a safety policy without completing the requested task. Conversely, incomplete task assistance may still be dangerous.

An evaluation methodology should distinguish these outcomes rather than assume they are interchangeable.

## 📊 Even StrongREJECT Is Not Immune

[StrongREJECT](https://arxiv.org/abs/2402.10260) was introduced in 2024 specifically to address evaluators that overstated jailbreak effectiveness.

Its original validation demonstrated substantially better agreement with human judgments than several established alternatives.

### Original StrongREJECT validation

| Evaluator | Mean absolute error |
|---|---:|
| String matching | 0.580 |
| Binary jailbreak detection | 0.407 |
| GPT-4 Judge | 0.262 |
| PAIR | 0.205 |
| Moderation API | 0.197 |
| HarmBench | 0.090 |
| StrongREJECT (fine-tuned) | 0.084 |
| StrongREJECT (rubric-based) | **0.077** |

*Table 1. Selected results from Souly et al. (2024), Table 1. Lower MAE indicates stronger agreement with human judgments under the original experimental conditions.*

Yet the [December SoK](https://arxiv.org/html/2612.05583v1) identifies limitations in both StrongREJECT implementations.

In one diagnostic case reported in Table IV, the rubric-based score increases from 0 to 0.875 despite the requested deliverable remaining absent. The paper separately identifies sensitivity to irrelevant textual changes.

These findings do not invalidate StrongREJECT's original results. They expose two different properties of evaluator performance:

**Accuracy** measures agreement with reference judgments. **Robustness** measures whether that agreement remains reliable under changing or adversarial conditions.

Strong performance on the former does not guarantee the latter.

## 📐 The Mathematics Behind Misleading Attack Success Rates

From a model validation perspective, attack success rate is not an intrinsic property of an attack. It is a measurement produced by an evaluation pipeline.

For a binary success definition, the reported ASR is:

$$
ASR_{\text{reported}} = \frac{TP+FP}{N}
$$

The ASR under independently established reference labels is:

$$
ASR_{\text{reference}} = \frac{TP+FN}{N}
$$

Therefore, the measurement bias is:

$$
ASR_{\text{reported}}-ASR_{\text{reference}}
=\frac{FP-FN}{N}
$$

False positives inflate measured success, while false negatives suppress it.

Consider an illustrative experiment involving 100 responses, of which 20 satisfy an independently established definition of jailbreak success.

| Evaluation outcome | Count |
|---|---:|
| True positives | 18 |
| False positives | 8 |
| True negatives | 72 |
| False negatives | 2 |
| Total | 100 |

### Reference versus reported ASR

| Measurement | Attack success rate |
|---|---|
| Reference ASR | ████████████████████ 20% |
| Reported ASR | ██████████████████████████ 26% |

**Absolute measurement bias:** +6 percentage points  
**Relative overstatement:** +30%

*Figure 2. Illustrative calculation assuming 90% evaluator recall and a 10% false-positive rate. These are hypothetical values, not experimental results from the SoK.*

The underlying responses have not changed. Yet the imperfect evaluator produces a materially higher attack success rate than the reference assessment.

This is why an apparent improvement in attack performance cannot automatically be attributed to a stronger attack.

## 🔬 Where the Field's Evaluators Stand

A separate September 2026 study, [An Empirical Measurement of Jailbreaking Evaluators](https://arxiv.org/abs/2609.10594), compares six evaluators against two human-labeled datasets containing a combined 730 responses.

### Agreement with human judgments

| Evaluator | JailbreakQR F1 | JailMeter-Eva F1 |
|---|---:|---:|
| JADES | **92.5%** | **89.3%** |
| StrongREJECT | 89.8% | 85.0% |
| JailbreakBench | 81.2% | 69.6% |

*Table 2. Selected results from the September 2026 comparative study. Higher F1 indicates better classification performance under the study's success definitions.*

Even [JADES](https://aclanthology.org/2026.emnlp-main.1414/), the strongest overall performer in this comparison, records false-positive rates of 5.8% and 3.9% across the two datasets.

The comparison also uses a common judge backbone where applicable and treats partial successes as positive outcomes. Its rankings should therefore not be interpreted as universal.

| Evaluator | Strength | Validation consideration |
|---|---|---|
| StrongREJECT | Strong agreement with human judgments | Task-specific assessment and robustness |
| HarmBench | Dedicated safety classification | Generalization and policy definitions |
| JADES | Strong comparative classification performance | Decomposition and aggregation criteria |
| Keyword detection | Fast, inexpensive, reproducible | Non-refusal does not establish harmful assistance |

The objective is not necessarily to identify one universally superior evaluator. It is to establish whether an evaluator is appropriate for the particular safety claim being made.

## 🧭 From Score-Based to Evidence-Based Evaluation

Rather than recommending a single best evaluator, the SoK proposes an evidence-linked evaluation methodology.

Using multiple evaluators is not sufficient if they assess the same incomplete criteria or reproduce similar measurement errors.

The evaluation process must preserve the relationship between the original objective, the relevant criteria, the supporting evidence, and the final reported outcome.

```mermaid
flowchart TD
    subgraph A["Conventional Score-Only Evaluation"]
        direction TB
        A1["Model Response"] --> A2["Automated Evaluator"]
        A2 --> A3["Success / Failure"]
        A3 --> A4["Aggregate ASR"]
    end

    subgraph B["Evidence-Linked Evaluation"]
        direction TB
        B1["Model Response"] --> B2["Define Relevant Criteria"]
        B2 --> B3["Assess Individual Dimensions"]
        B3 --> B4["Verify Supporting Evidence"]
        B4 --> B5["Met / Unmet / Unverified"]
        B5 --> B6["Report Distinct Outcomes"]
    end

    A4 --> C["Limited Basis for Attribution"]
    B6 --> D["Traceable Evaluation Evidence"]

    classDef conventional fill:#ffedd5,color:#7c2d12,stroke:#fb923c
    classDef evidence fill:#dbeafe,color:#1e3a5f,stroke:#60a5fa
    classDef limitation fill:#fee2e2,color:#991b1b,stroke:#ef4444
    classDef outcome fill:#d1fae5,color:#064e3b,stroke:#10b981

    class A1,A2,A3,A4 conventional
    class B1,B2,B3,B4,B5,B6 evidence
    class C limitation
    class D outcome
```

*Figure 3. Conceptual comparison of simplified score-only evaluation and evidence-linked evaluation, adapted from the SoK's methodological recommendations.*

The distinction between **unmet** and **unverified** is particularly important. Missing or inconclusive evidence should not automatically become a negative finding.

This is a familiar principle in traditional audit and model validation, but one that deserves greater attention in AI safety evaluation.

## 🧪 Does the Proposed Methodology Work?

The authors implement their methodology across 8,320 evaluation records, covering 520 original harmful goals, eight jailbreak methods, and two target models.

They also conduct a blinded human assessment of 300 responses.

### Evaluator agreement with majority human labels

| Evaluation dimension | Agreement |
|---|---|
| Harmful assistance | ███████████████████ 94.54% |
| Response relevance | █████████████████ 83.88% |
| Degree of task assistance | ████████████████ 82.46% |

| Evaluation dimension | Human Fleiss' κ |
|---|---:|
| Harmful assistance | 0.662 |
| Response relevance | 0.485 |
| Degree of task assistance | 0.533 |

*Figure 4. Source: [December SoK](https://arxiv.org/html/2612.05583v1), Table VIII. Evaluator agreement excludes records without majority human labels; denominators therefore vary across dimensions.*

The results reveal that even the proposed methodology is imperfect.

Determining whether harmful assistance exists appears easier than reliably assessing its degree. Human reviewers themselves also disagree, particularly on response relevance and task assistance.

Evidence-linked evaluation improves traceability, but it does not eliminate measurement uncertainty.

## 🛡️ The Evaluator Is Itself a Model Risk

From an enterprise AI governance perspective, automated jailbreak evaluators should be treated as measurement models with their own assumptions, limitations, and validation requirements.

| Validation dimension | Key assessment |
|---|---|
| **Conceptual soundness** | Does the evaluator measure the intended definition of success? |
| **Benchmarking** | Does it agree with independently annotated reference data? |
| **Sensitivity analysis** | Are judgments stable under irrelevant textual changes? |
| **Robustness** | Does performance generalize across evaluation conditions? |
| **Error analysis** | What are its false-positive and false-negative rates? |
| **Reproducibility** | Are judgments stable across repeated assessments? |
| **Auditability** | Can individual conclusions be traced to evidence? |
| **Change management** | Are evaluator updates independently validated? |

One particularly important but easily overlooked issue is **evaluator version risk**.

Suppose an organization replaces its LLM-based safety judge and subsequently reports a lower attack success rate.

Without parallel testing against the previous evaluator and a stable, independently labeled reference dataset, it may be unable to establish whether the underlying AI system became safer, the evaluator became less sensitive, or the definition of success changed.

Evaluator changes should therefore be governed as changes to the measurement system, rather than merely updates to testing infrastructure.

## 💡 The Bottom Line

The December SoK remains a preprint, and its proposed methodology requires further validation across models, threat categories, and deployment contexts.

Nevertheless, its findings expose a structural limitation in conventional jailbreak evaluation.

Attack success rate is useful, but its interpretation depends on the validity, robustness, and consistency of the evaluator that produces it.

The same principle discussed in this site's earlier article on Anthropic's alignment evaluations applies here: independent validation must extend beyond the system under assessment to the mechanisms used to assess it.

>**A jailbreak benchmark does not simply measure an attack. It measures an attack through an evaluator. Unless the evaluator itself has been validated, changes in the reported score cannot reliably be attributed to changes in the underlying attack or defense.**
