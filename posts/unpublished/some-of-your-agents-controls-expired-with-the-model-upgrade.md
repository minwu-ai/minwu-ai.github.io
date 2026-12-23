---
title: "Some of Your Agent's Controls May Have Expired With the Model Upgrade"
date: 2026-12-21
slug: some-of-your-agents-controls-expired-with-the-model-upgrade
tag: Agentic AI, AI Governance
excerpt: "Anthropic's agent-harness experiments show that excessive scaffolding can increase costs by 11% to 89%, while a poorly calibrated resource signal can severely degrade task completion. The governance challenge is determining which controls remain necessary as models evolve."
takeaway: "Capability-compensating controls are model-dependent, while security and authorization objectives persist across model generations. Model upgrades should trigger reassessment of control effectiveness, recalibration of settings, and retirement of redundant scaffolding only when independent validation supports the change."
cover: "/assets/Agent Control Debt.png"
cover_alt: "Illustration: Agent Control Debt — a modern AI engine constrained by outdated scaffolding, while its essential safety boundaries remain intact."
published: true
---

The most instructive number in Anthropic's new agent-harness playbook comes from a constraint that enforced nothing at all.

Engineers gave Claude a 6,000-token budget for a shift of twelve support tickets and displayed a running countdown. No limit was enforced. Yet resolution of late-shift tickets fell from 100% to 41%, compared with an otherwise equivalent 40,000-token budget.

The agent began abandoning work and writing handoff notes that no subsequent process consumed.

### The effect of an unenforced token budget

| Displayed budget | Late-shift tickets resolved |
|---|---|
| 40,000 tokens | ████████████████████ 100% (90/90) |
| 6,000 tokens | ████████ 41% (37/90) |

**Decline: 59 percentage points.**

*Figure 1. Source: [Anthropic's harness experiments](https://claude.dev/blog/unhobbling-agent-harnesses/), Figure 8. Results cover the final five tickets of each shift across 18 shifts.*

No enforced limit was reached. The informational countdown itself influenced the agent to stop working prematurely.

The scaffolding surrounding an AI model is not a neutral wrapper. It is a behavioral intervention whose effectiveness can change as the underlying model evolves.

## 💸 Four Controls, Priced

On December 8, Anthropic engineer Lance Martin published [*Unhobbling agent harnesses*](https://claude.dev/blog/unhobbling-agent-harnesses/), accompanied by two audit specifications, `harness-audit` and `prompt-audit`, in the [`anthropics/skills` repository](https://github.com/anthropics/skills/tree/main/skills/claude-api).

The playbook identifies three recurring problems: compensating for limitations newer models may no longer exhibit, prescribing unnecessary execution procedures, and distorting the resource signals models use to manage their work.

Four examples carry measurable cost increases.

| Harness component | Baseline | With intervention | Cost increase |
|---|---:|---:|---:|
| Per-tool-call reviewer | 1.81¢ | 3.42¢ | **89%** |
| Mandatory sub-agent delegation | 1.63¢ | 2.52¢ | **55%** |
| Verification ritual | 1.59¢ | 1.95¢ | **23%** |
| Blanket diligence instruction | 1.59¢ | 1.77¢ | **11%** |

### Additional cost per ticket

| Intervention | Relative cost increase |
|---|---|
| Per-tool-call reviewer | ██████████████████ 89% |
| Mandatory delegation | ███████████ 55% |
| Verification ritual | █████ 23% |
| Diligence instruction | ██ 11% |

*Figure 2. Source: Anthropic, Figures 2, 3, 6 and 9. Each intervention was evaluated separately against its own baseline. The percentages are not additive.*

Anthropic reports no accuracy improvement from the per-tool-call reviewer or the redundant verification ritual.

More strikingly, Claude Code itself removed over 80% of its system prompt for Opus 5 and Fable 5 without a measurable deterioration in coding evaluation performance.

These results do not establish that such controls were previously effective, or that their removal preserves safety under every condition.

Nevertheless, they demonstrate that scaffolding motivated by historical model limitations can become counterproductive.

This extends a pattern I examined in September in [The Harness Effect](https://minwu-ai.github.io/the-harness-effect-why-orchestration-design-can-matter-more/), where a [Writer preprint](https://arxiv.org/abs/2607.06906) reported a 41% reduction in task costs from changing the orchestration layer while keeping the models constant.

That study also found quality regressions concentrated among smaller models executing orchestration-heavy tasks. Anthropic's experiments illustrate a complementary problem: newer models can also be constrained by excessive scaffolding.

**Harness effectiveness is model-dependent. Neither more structure nor less structure is inherently better.**

## 🧩 The Question That Sorts Them

The most useful contribution is not the list of anti-patterns. It is the classification methodology.

Anthropic's [`harness-audit.md`](https://github.com/anthropics/skills/blob/c82f95b/skills/claude-api/shared/harness-audit.md), introduced in its December 4 repository update and examined in detail by [AgentsPulse](https://agentspulse.github.io/tutorials/unhobbling-agent-harnesses/), asks whether the target model can already perform the function that a harness component was introduced to provide.

Its classification separates four types of components.

| Class | Purpose | Appropriate action |
|---|---|---|
| **1. Capability compensation** | Address model limitations | Test for retirement |
| **2. Model-specific settings** | Tune delegation, verification and autonomy | Recalibrate |
| **3. Measured parameters** | Manage budgets, timeouts and resource limits | Measure and tune |
| **4. External facts and boundaries** | Supply information or enforce constraints the model cannot independently establish | Preserve and validate |

```mermaid
flowchart TD
    A["Agent Harness Component"]

    A --> B["Capability Compensation"]
    A --> C["Model-Specific Settings"]
    A --> D["Measured Parameters"]
    A --> E["External Facts and Boundaries"]

    B --> F["Test for Retirement"]
    C --> G["Recalibrate"]
    D --> H["Measure and Tune"]
    E --> I["Preserve and Validate"]

    classDef base fill:#334155,color:#ffffff,stroke:#475569
    classDef retire fill:#ffedd5,color:#7c2d12,stroke:#fb923c
    classDef tune fill:#dbeafe,color:#1e3a5f,stroke:#60a5fa
    classDef preserve fill:#d1fae5,color:#064e3b,stroke:#10b981

    class A base
    class B,F retire
    class C,D,G,H tune
    class E,I preserve
```

*Figure 3. Harness component classification, adapted from Anthropic's audit specification.*

Class 3 is particularly important. Apart from narrowly defined API compatibility exceptions, the audit does not substitute arbitrary new values for unmeasured resource parameters.

Replacing one unsupported assumption with another is not validation.

And a proposed removal remains a hypothesis until tested.

## 🛡️ The Controls That Must Not Disappear

"Claude Code removed 80% of its system prompt" is the finding most likely to be misinterpreted.

Anthropic's audit specification explicitly protects deterministic tests, permission gates, security monitors, prompt-injection defenses, completion checks, and file-staleness checks.

It also distinguishes routine quality reviewers from reviewers responsible for enforcing safety or security policies.

An automated reviewer instructed only to block unsafe actions, without a clearly defined policy, is flagged for owner clarification rather than automatically removed.

That is a familiar control design and documentation problem: the organization cannot confidently assess a control's necessity or effectiveness without understanding its objective.

The distinction is particularly important because unchanged task accuracy does not establish unchanged safety.

A reviewer may contribute little to average task performance while preventing an infrequent but consequential policy violation.

| Capability-compensating scaffolding | Boundary-enforcing controls |
|---|---|
| Mandatory planning steps | Access authorization |
| Redundant quality reviews | Security policy enforcement |
| Blanket verification instructions | Data-access restrictions |
| Prescriptive delegation | Required human approvals |

The left-hand components may become redundant as models improve. The objectives on the right persist across model generations.

Their implementations, however, must still be reassessed as capabilities and risks evolve.

**A control objective may remain valid even when its original implementation no longer is.**

## 🔁 A Model Release Is a Re-Validation Trigger

Anthropic's audit is a static assessment. It examines the harness but does not itself establish the operating effectiveness of proposed changes.

Its verification guidance recommends testing individual changes against representative full-length tasks, reproducing the original failure before removing its safeguard, measuring cost per completed task, and repeating the assessment after model releases and harness changes.

This translates naturally into independent model validation.

### Model–harness regression testing

| | Existing harness | Revised harness |
|---|---|---|
| **Existing model** | A — Production baseline | B — Harness-only effect |
| **New model** | C — Model-upgrade effect | D — Combined configuration |

*Table 1. Proposed validation design for separating model changes from harness changes, where all four configurations are feasible.*

Comparing A with C isolates the model upgrade under the existing harness. Comparing C with D assesses the harness revision under the new model.

The interaction between the two changes is also important: a harness modification that benefits the new model may degrade the existing one.

Each configuration should be assessed against multiple dimensions.

- Task completion and output quality.
- Recurrence of the original failure.
- Policy violations and unauthorized actions.
- Cost per completed task, including sub-agents and retries.
- Latency, premature termination and truncated execution.

For safety-critical controls, the absence of observed failures in a small evaluation is not sufficient evidence for removal.

This connects directly to my earlier discussion of [why agent pass rates alone are insufficient](https://minwu-ai.github.io/why-your-agents-pass-rate-alone-isnt-enough/).

It also offers a practical response to the governance gap discussed in [SR 26-2's GenAI Carve-Out](https://minwu-ai.github.io/sr-26-2-s-genai-carve-out-is-the-governance-gap-banks-must-n/): organizations can extend traditional model risk management principles through event-driven validation of the entire agent system.

## 📋 Agent Control Debt

The reason harness complexity accumulates is structural.

Introducing a new control after an incident is relatively easy to justify. Removing an existing one requires evidence, ownership and an explicit decision.

Without a formal reassessment process, controls accumulate even after their original assumptions have changed.

I would describe this as **agent control debt**.

```mermaid
flowchart TD
    A["Model Failure or Limitation"] --> B["Introduce Harness Control"]
    B --> C["Record Objective, Assumption<br/>and Target Model"]
    C --> D["Model or Harness Update"]
    D --> E["Independent Re-Validation"]

    E --> F{"Control Still Necessary?"}

    F -->|"Yes"| G["Retain or Strengthen"]
    F -->|"Partially"| H["Recalibrate"]
    F -->|"No, Supported by Evidence"| I["Authorize Retirement"]

    G --> J["Update Control Inventory"]
    H --> J
    I --> J

    J --> D

    classDef base fill:#334155,color:#ffffff,stroke:#475569
    classDef assessment fill:#dbeafe,color:#1e3a5f,stroke:#60a5fa
    classDef decision fill:#ffedd5,color:#7c2d12,stroke:#fb923c
    classDef outcome fill:#d1fae5,color:#064e3b,stroke:#10b981

    class A,B,C base
    class D,E assessment
    class F decision
    class G,H,I,J outcome
```

*Figure 4. Proposed agent control lifecycle management framework.*

An enterprise agent control inventory should document more than the existence of a safeguard.

| Inventory field | Purpose |
|---|---|
| Control objective | Risk being mitigated |
| Control classification | Capability compensation, tuning, resource management or boundary enforcement |
| Target model and version | Configuration for which the control was designed |
| Original failure scenario | Reproducible justification for introducing it |
| Validation evidence | Evidence of continuing effectiveness |
| Control owner | Accountability for modification or retirement |
| Reassessment trigger | Model releases, harness changes or changing risk exposure |

The objective is not to assign every control an arbitrary expiration date. It is to establish a continuing-validity requirement.

## ⚠️ What the Evidence Does Not Establish

Anthropic's experiments use a synthetic support-desk environment, not a production deployment.

Its illustrative audit exercise reduced average cost per ticket from 2.23¢ to 1.72¢, while accuracy increased from 99.1% to 99.9%. However, the eight anti-patterns were deliberately introduced by Anthropic itself.

The findings therefore require independent validation before generalization.

The evidence also does not justify transferring recommendations indiscriminately across different model families, fallback configurations, or business processes.

A harness supporting multiple models must be validated against each supported execution route, particularly where security or regulatory controls are involved.

## 🎯 The Bottom Line

Agent governance has largely focused on whether a model is sufficiently capable, reliable and safe to deploy.

Anthropic's experiments expose another dimension: whether the controls designed around earlier model capabilities remain appropriate after an upgrade.

Some scaffolding may become redundant. Some settings require recalibration. Some safeguards must remain or become stronger.

The governance failure is not having too many controls. It is having controls whose continuing necessity and effectiveness nobody is responsible for establishing.

>**A model upgrade changes the assumptions underlying the control environment. It should trigger validation not only of the new model, but also of the controls surrounding it.**

The harness is accumulating its own control debt. Organizations need an inventory, an accountable owner, and a validation process capable of managing it.
