---
title: "NIST's AI Framework Just Became the 'Super Intelligence' Framework. The Agentic Guidance Inside Is the Part That Matters."
date: 2026-12-11
slug: nist-s-ai-framework-just-became-the-super-intelligence-frame
tag: Regulation & Policy, Agentic AI
excerpt: "NIST's December 9 draft update to its flagship AI risk framework adds real agentic-system guidance even as its headline-grabbing rename traces back to an executive order, not new technical judgment."
takeaway: "The 'Super Intelligence' rename is a terminology mandate from Executive Order 14434, not a technical escalation — but buried in the same draft is NIST's first real attempt at agentic-AI guidance, and it is thinner than the framing suggests, with only two uses of the word 'agentic' across the document."
cover: "/assets/"
cover_alt: "Illustration: "
published: false
---

## 🔍 What actually happened

On December 9, 2026, NIST released the initial public draft of what it is now calling the [Super Intelligence Risk Management Framework 2.0 (SI RMF 2.0, NIST SP 2400-101)](https://www.nist.gov/itl/si-risk-management-framework/si-ai-rmf-development) — the first update to the 2023 AI RMF, open for public comment until February 8, 2027. The rename is not NIST's editorial choice: it traces directly to [Executive Order 14434](https://www.whitehouse.gov/wp-content/uploads/2026/09/eo-14434.pdf), signed September 29, 2026, which directs executive agencies to use "Super Intelligence" and "SI" in place of "Artificial Intelligence" and "AI" in official correspondence, public communications, websites, reports, policy documents, and other non-statutory documents. The order is explicit that this is terminology, not substance: "Super Intelligence" and "SI" mean the technologies and systems encompassed by the term "artificial intelligence" as defined in section 9401(3) of title 15, United States Code.

This follows directly from [SR 26-2's AI Carve-Out Collides With What Banks Say Is Their Biggest Scaling Barrier](https://minwu-ai.github.io/sr-26-2-s-carve-out-collides-with-banking-s-own-survey-data-/), which established that federal banking supervisors excluded generative and agentic AI from their revised model risk management guidance. NIST's draft runs the opposite direction — toward, not away from, agentic systems — making this a useful cross-regulator comparison rather than a repeat of that story.

## ⚙️ The rename is noise; the agentic guidance is signal

Strip away the terminology shift and the structural core is unchanged. NIST's own framework page confirms the draft revises the guidelines in response to the July 2025 White House AI Action Plan, and independent analysis found the update keeps the four core functions (Govern, Map, Measure, Manage) and the 72 subcategories, stays backward compatible with existing crosswalks and profiles, and adds more attention to newer architectures such as agentic and generative systems. Every subcategory ID carries over unchanged: 19 under Govern, 18 under Map, 22 under Measure and 13 under Manage.

The agentic additions, where they exist, are concrete rather than aspirational. The draft notes that agentic SI systems may be designed with clear scope constraints, traceable logging, and permission controls such as identity management and least-privilege design, and it points to the NIST Cybersecurity Framework 2.0 and NIST guidance on adversarial machine learning. That is a meaningfully more technical posture on agents than the 2023 original had — [prior coverage](https://minwu-ai.github.io/sr-26-2-s-carve-out-collides-with-banking-s-own-survey-data-/) of SR 26-2 found banking supervisors doing the inverse: carving agentic systems out entirely rather than writing controls for them.

```mermaid
flowchart LR
    A[AI RMF 1.0<br/>Jan 2023] -->|EO 14434<br/>Sep 29, 2026| B[Rename: SI RMF]
    A -->|AI Action Plan<br/>Jul 2025| C[Content update]
    B --> D[SI RMF 2.0 Draft<br/>Dec 9, 2026]
    C --> D
    D --> E[Public comment<br/>through Feb 8, 2027]
    D -.agentic scope<br/>constraints, logging,<br/>least privilege.-> F[New: Agentic guidance]
```

But the gap between framing and substance is worth sitting with. One independent text analysis of the 44-page draft found that despite NIST's note on agentic systems, the draft uses the word "agentic" only twice in 44 pages. That is thin coverage for a revision whose public rollout leans heavily on "evolving SI architectures, such as agentic and generative SI" as a headline justification, per [NIST's own release](https://www.nist.gov/news-events/news/2026/12/nist-drafts-updated-super-intelligence-risk-management-framework-seeks).

## 🧭 Where this leaves practitioners

| | NIST SI RMF 2.0 (draft) | SR 26-2 (banking) |
|---|---|---|
| Agentic AI treatment | Adds scope/logging/permission guidance | Explicitly excluded
