---
title: "NIST's AI Framework Is Becoming the 'Super Intelligence' Framework. The Agentic AI Gap Is the Part That Matters."
date: 2026-12-16
slug: nist-s-ai-framework-just-became-the-super-intelligence-frame
tag: Regulation & Policy, Agentic AI
excerpt: "NIST's December 9 draft preserves the architecture of its flagship AI risk framework under a federally mandated new name. It recognizes agentic AI risks but stops short of translating them into explicit outcomes within its 72 Core subcategories."
takeaway: "The Super Intelligence rename does not establish a new technical capability threshold. The more consequential issue is that NIST recognizes agentic AI risks without fully integrating agent-specific outcomes into its framework's Core, leaving organizations responsible for translating general principles into testable controls and independently validated safeguards."
cover: "/assets/AI Governance_ Choosing the Right Path.png"
cover_alt: "Illustration: NIST’s evolving AI risk framework — recognizing agentic AI risks is only the first step toward effective controls and independent validation."
published: true
---

## 🔍 What Actually Happened

On December 9, 2026, NIST released the initial public draft of its [Super Intelligence Risk Management Framework 2.0 (SI RMF 2.0, NIST SP 2400-101)](https://www.nist.gov/itl/si-risk-management-framework/si-ai-rmf-development), the first major revision of its 2023 AI Risk Management Framework. Public comments are open until February 8, 2027.

The headline-grabbing rename traces directly to [Executive Order 14434](https://www.whitehouse.gov/wp-content/uploads/2026/09/eo-14434.pdf), signed September 29, 2026, which directs federal executive agencies to replace "Artificial Intelligence" and "AI" with "Super Intelligence" and "SI" across official non-statutory communications.

For implementing the order, the new terminology refers to technologies and systems encompassed by the existing statutory definition of artificial intelligence.

It does not establish that current AI systems have achieved superintelligence in the technical sense.

The order separately directs the preparation of proposed legislative language addressing a potential future statutory definition. That is a distinct development from the immediate terminology mandate.

Meanwhile, the substantive framework revision follows the July 2025 [America's AI Action Plan](https://www.whitehouse.gov/wp-content/uploads/2025/07/Americas-AI-Action-Plan.pdf), which called for changes to NIST's framework, including its treatment of certain policy-related risks.

```mermaid
flowchart TD
    A["AI RMF 1.0<br/>January 2023"]

    A --> B["AI Action Plan<br/>July 23, 2025"]
    A --> C["Executive Order 14434<br/>September 29, 2026"]

    B --> D["Substantive Framework Revision"]
    C --> E["Federal Terminology Mandate"]

    D --> F["SI RMF 2.0 Public Draft<br/>December 9, 2026"]
    E --> F

    F --> G["Public Comment Deadline<br/>February 8, 2027"]

    classDef original fill:#334155,color:#ffffff,stroke:#475569
    classDef technical fill:#dbeafe,color:#1e3a5f,stroke:#60a5fa
    classDef policy fill:#ffedd5,color:#7c2d12,stroke:#fb923c
    classDef outcome fill:#d1fae5,color:#064e3b,stroke:#10b981

    class A original
    class B,D technical
    class C,E policy
    class F,G outcome
```

*Figure 1. The terminology mandate and substantive framework revision have distinct policy origins.*

The rename may attract the headlines. The more important question for practitioners is what has actually changed beneath it.

## ⚙️ Same Architecture, Different Substance

Comparing the [original AI RMF 1.0](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-1.pdf) with the [SI RMF 2.0 draft](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.2400-101.ipd.pdf) reveals substantial structural continuity.

All four Core functions and 72 subcategories remain.

### Framework Core structure

| Function | AI RMF 1.0 | SI RMF 2.0 Draft |
|---|---:|---:|
| GOVERN | 19 | 19 |
| MAP | 18 | 18 |
| MEASURE | 22 | 22 |
| MANAGE | 13 | 13 |
| **Total** | **72** | **72** |

### Distribution of Core subcategories

| Function | Subcategories |
|---|---|
| GOVERN | ███████████████████ 19 |
| MAP | ██████████████████ 18 |
| MEASURE | ██████████████████████ 22 |
| MANAGE | █████████████ 13 |

*Figure 2. Both versions retain the same Core structure and subcategory numbering.*

This continuity facilitates compatibility with existing crosswalks, organizational profiles, and control libraries.

However, retaining the same identifiers does not mean retaining the same substantive outcomes.

A December 11 [comparative analysis by the Cloud Security Alliance](https://labs.cloudsecurityalliance.org/wp-content/uploads/2026/12/CSA_research_note_nist_si_rmf_2_0_draft_20261211-csa-styled.pdf) identifies several meaningful wording changes, which can also be examined directly in the two NIST documents.

| Subcategory | AI RMF 1.0 | SI RMF 2.0 Draft |
|---|---|---|
| GOVERN 4.1 | Safety-first culture | Risk-aware culture |
| MEASURE 2.11 | Fairness and bias | Fairness, accuracy, and systematic error |
| MEASURE 2.12 | Environmental impact and sustainability | Energy, compute, and resource efficiency |
| MEASURE 2.13 | Effectiveness of testing metrics | Continuing effectiveness relative to alternative measurement approaches |
| MEASURE 3.3 | Feedback and appeals | Explicit tracking and measurement of overrides |
| MANAGE 1.1 | Development and deployment decisions | System authorization and reauthorization |
| MANAGE 2.1 | Resources and non-AI alternatives | Risk-based resource allocation |

*Table 1. Selected changes, summarized rather than reproduced verbatim. The CSA analysis is preliminary, AI-assisted research that has not undergone its formal review process.*

These changes reflect technical modernization as well as shifts in policy priorities, including the AI Action Plan's direction concerning misinformation, diversity, equity and inclusion, and climate change.

For organizations that have already mapped their governance programs to AI RMF 1.0, the distinction is consequential.

**Structural backward compatibility does not guarantee substantive control equivalence.**

Existing mappings may remain technically intact while the underlying control objectives require reassessment.

## 🤖 The Agentic AI Guidance: Recognition Without Integration

According to [NIST's December 9 announcement](https://www.nist.gov/news-events/news/2026/12/nist-drafts-updated-super-intelligence-risk-management-framework-seeks), the revision addresses evolving AI architectures, including generative and agentic systems.

Section 3.3 of the draft identifies several concrete security measures relevant to agentic systems:

- Clearly defined operating scope.
- Traceable execution logging.
- Identity and permission management.
- Least-privilege design.

The draft also references the NIST Cybersecurity Framework 2.0 and adversarial machine learning guidance.

These are useful additions. But their placement reveals an important limitation.

Across the 44-page draft, the word "agentic" appears only twice — in Section 3.3, addressing security and resilience, and in Appendix B, acknowledging areas where further guidance may be needed.

| Draft characteristic | Count |
|---|---:|
| Document pages | 44 |
| Core subcategories | 72 |
| Explicit mentions of "agentic" | 2 |
| Explicitly agent-specific Core subcategories | **0** |

```mermaid
flowchart TD
    A["SI RMF 2.0 Draft<br/>44 Pages"]

    A --> B["Section 3.3 — Page 19"]
    A --> C["Framework Core"]
    A --> D["Appendix B — Page 39"]

    B --> E["Agent Scope, Logging,<br/>Identity and Permissions"]

    C --> F["72 General Subcategories<br/>0 Explicitly Agent-Specific"]

    D --> G["Acknowledgment of<br/>Further Guidance Needs"]

    classDef base fill:#334155,color:#ffffff,stroke:#475569
    classDef guidance fill:#dbeafe,color:#1e3a5f,stroke:#60a5fa
    classDef gap fill:#ffedd5,color:#7c2d12,stroke:#fb923c

    class A base
    class B,D,E,G guidance
    class C,F gap
```

*Figure 3. The placement of explicit agentic AI references. General Core outcomes remain applicable to agentic systems, even without dedicated subcategories.*

The keyword count alone is not a reliable measure of regulatory adequacy.

The more significant finding is that agentic AI is discussed outside the framework's Core — the part organizations commonly use to establish governance outcomes, develop control mappings, and structure assessments.

NIST recognizes the risks but has not yet fully integrated agent-specific outcomes into that structure.

## 🧩 NIST Has Already Done More Specialist Work

The December draft is not NIST's first effort to address agentic AI.

Earlier in 2026, NIST published an [Agent Identity and Authorization Concept Paper](https://www.nist.gov/news-events/news/2026/02/new-concept-paper-identity-and-authority-software-agents) and launched its [AI Agent Standards Initiative](https://www.nist.gov/news-events/news/2026/02/announcing-ai-agent-standards-initiative-interoperable-and-secure), focusing on secure and interoperable agent ecosystems.

| Date | Development |
|---|---|
| February 5, 2026 | Agent Identity and Authorization Concept Paper |
| February 17, 2026 | AI Agent Standards Initiative |
| September 29, 2026 | [Agent identity consultation findings](https://www.nist.gov/news-events/news/2026/09/comments-software-and-agentic-ai-identity-concept-paper) |
| December 9, 2026 | SI RMF 2.0 initial public draft |

The issue, therefore, is not an absence of institutional attention.

It is the gap between NIST's specialist work on agentic systems and its integration into the flagship risk management framework.

A technology-neutral Core offers flexibility and may appropriately leave detailed implementation guidance to companion profiles and standards. But that flexibility also transfers significant responsibility to organizations adopting the framework.

## 🏛️ NIST and Banking Regulators: Different Paths, Similar Implementation Challenges

This site's earlier article, [SR 26-2's AI Carve-Out Collides With What Banks Say Is Their Biggest Scaling Barrier](https://minwu-ai.github.io/sr-26-2-s-carve-out-collides-with-banking-s-own-survey-data-/), examined the exclusion of generative and agentic AI from revised federal banking model risk management guidance.

NIST's draft provides an interesting comparison.

| Dimension | NIST SI RMF 2.0 | SR 26-2 |
|---|---|---|
| Status | Initial public draft | Issued supervisory guidance |
| Purpose | Cross-sector AI risk management | Banking model risk management |
| Nature | Voluntary framework | Supervisory guidance |
| Generative AI | Within scope | Explicitly excluded |
| Agentic AI | Within scope, limited explicit guidance | Explicitly excluded |
| Implementation | Translate general outcomes into controls | Establish appropriate internal governance outside this guidance |

These are different institutional instruments, not necessarily contradictory regulatory positions.

Importantly, [SR 26-2](https://www.federalreserve.gov/frrs/guidance/supervisory-guidance-on-model-risk-management.htm) leaves the management of risks associated with excluded systems to banks' internal risk management practices.

Neither framework removes an organization's responsibility to manage agentic AI risk.

Both leave substantial discretion over how that responsibility is operationalized.

## 🛡️ From Risk Recognition to Control Validation

From an enterprise AI governance perspective, recognizing agentic AI risk is only the first step.

A framework may identify least privilege, execution boundaries, and traceable logging as desirable safeguards. Organizations still need to determine how those safeguards should be implemented and how their effectiveness can be demonstrated.

```mermaid
flowchart TD
    A["Risk Recognition<br/>NIST SI RMF 2.0"]

    A --> B["Scope Constraints · Logging<br/>Identity · Least Privilege"]

    B --> C["Implementation Gap<br/>Translate Principles into Testable Controls"]

    C --> D["Enterprise Control Design<br/>Permissions · Execution Boundaries<br/>Monitoring · Human Intervention"]

    D --> E["Independent Validation<br/>Adversarial Testing · Behavioral Testing<br/>Control Effectiveness Assessment"]

    E --> F["Operating Evidence<br/>Demonstrated Control Effectiveness"]

    classDef framework fill:#dbeafe,color:#1e3a5f,stroke:#60a5fa
    classDef gap fill:#ffedd5,color:#7c2d12,stroke:#fb923c
    classDef control fill:#e0e7ff,color:#3730a3,stroke:#818cf8
    classDef assurance fill:#d1fae5,color:#064e3b,stroke:#10b981

    class A,B framework
    class C gap
    class D control
    class E,F assurance
```

*Figure 4. A proposed enterprise governance approach for translating general agentic AI risk principles into independently validated controls.*

The following illustrates how organizations might operationalize those principles.

| Agentic risk domain | Control design | Independent validation |
|---|---|---|
| **Autonomy and scope** | Defined execution boundaries | Test whether unauthorized tasks are prevented |
| **Identity and permissions** | Least privilege and delegated authorization | Assess unauthorized action prevention |
| **Tool invocation** | Approved tools and action-level policies | Test enforcement of tool-use restrictions |
| **Execution traceability** | Tamper-resistant action logs | Verify completeness and reconstructability |
| **Human oversight** | Approval gates and termination mechanisms | Test intervention and emergency shutdown |
| **Multi-agent interactions** | Delegation and communication boundaries | Assess cascading failures and unauthorized coordination |
| **Model updates** | Change management and reauthorization | Perform regression and behavioral testing |
| **Automated monitoring** | Validated detection and reporting mechanisms | Assess detection accuracy and reporting integrity |

*Table 2. Illustrative control and validation practices proposed by the author, not explicit requirements of the NIST draft.*

This distinction is particularly important for agentic systems because risk extends beyond generated content to actions taken, permissions exercised, tools invoked, and external systems affected.

Validating the foundation model alone is therefore insufficient. The agent's orchestration, execution environment, and surrounding controls also require assessment.

## 📐 A Connection to Validating the Validator

One particularly relevant provision is MEASURE 2.13, which addresses the effectiveness of testing, evaluation, verification, and validation (TEVV).

The revised language emphasizes continuing assessment of the effectiveness of measurement approaches relative to alternatives.

This connects directly to two recent articles on this site: [Anthropic's alignment assurance paradox](https://minwu-ai.github.io/anthropic-says-its-newest-model-is-better-at-hiding-things-f/) and [the measurement limitations of jailbreak evaluators](https://minwu-ai.github.io/jailbreak-scores-can-rise-without-a-stronger-attack-a-100-pa/).

Both demonstrate why the mechanisms used to evaluate AI systems must themselves be validated.

For agentic AI, that principle extends to automated monitors, policy-enforcement mechanisms, and behavioral evaluators.

An execution monitor that fails to recognize unauthorized behavior — or recognizes it but fails to report it — can create an appearance of effective oversight without providing reliable assurance.

Even without dedicated agentic subcategories, the framework's existing TEVV provisions offer a foundation for addressing this risk.

## 💡 The Bottom Line

NIST's proposed transition from AI RMF to SI RMF does not establish a new technical threshold for artificial intelligence.

The more consequential development is that the framework retains its familiar architecture while revising its underlying outcomes and acknowledging risks associated with increasingly autonomous AI systems.

For practitioners, two challenges follow.

Existing framework mappings need substantive reassessment, not merely updated terminology. And agentic AI risk recognition needs to be translated into enforceable controls, independent testing, and evidence of operating effectiveness.

NIST's draft remains open for public comment, providing an opportunity to better integrate its specialist agentic AI work into the broader risk management framework.

Ultimately, the effectiveness of an AI governance framework will not be determined by what the technology is called, or even by how many risks the framework acknowledges.

>**Recognizing a risk is not the same as defining controls to manage it. Defining controls is not the same as demonstrating that they work.**
