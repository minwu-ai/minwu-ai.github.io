---
title: "Some of Your Agent's Controls Expired With the Model Upgrade"
date: 2026-12-22
slug: some-of-your-agents-controls-expired-with-the-model-upgrade
tag: Agentic AI, AI Governance
excerpt: "Anthropic measured what happens when scaffolding written for an older model stays in place on a newer one: between 11% and 89% more cost per task, with no accuracy gain, and in one case a collapse from 100% to 41% task completion. The harder finding is the other half — the controls that must never be removed, and the test that tells them apart."
takeaway: "A control that compensates for a model limitation has a shelf life tied to a model version. A control that enforces a boundary does not. Most agent control inventories do not record which kind each entry is, which means a model upgrade silently converts some controls into pure cost and leaves no one accountable for noticing."
cover: "/assets/"
cover_alt: "Illustration: "
published: false
---

The most instructive number in Anthropic's new agent-harness playbook comes from a control that enforced nothing at all.

Engineers gave Claude a 6,000-token budget for a shift of twelve support tickets and displayed a running countdown. No limit was enforced; the counter was purely informational. Late-shift ticket resolution fell from 100% (90 of 90) to [41% (37 of 90) across eighteen shifts](https://claude.dev/blog/unhobbling-agent-harnesses/). The model, watching a number it believed to be scarce, began abandoning tickets early and drafting hand-off notes for a next shift that did not exist.

Nothing was blocked. Nothing failed. A piece of context intended as a guardrail became the direct cause of a 59-point drop in completed work.

That is the uncomfortable shape of the whole report: the scaffolding teams build around models is not a neutral safety wrapper. It is an intervention with measurable effects, and some of those effects go the wrong way the moment the underlying model improves.

## 💸 Four controls, priced

Anthropic engineer Lance Martin published [*Unhobbling agent harnesses*](https://claude.dev/blog/unhobbling-agent-harnesses/) on December 8, alongside two open-source audit rulebooks in the [`anthropics/skills` repository](https://github.com/anthropics/skills/tree/main/skills/claude-api). The playbook groups common harness mistakes into three families: patching a capability gap the model no longer has, dictating how it must solve a problem, and distorting the signals it uses to pace itself.

Four of those patterns carry price tags from a controlled toy support-desk suite:

| Legacy control | What it was built to prevent | Measured effect |
|---|---|---|
| Per-tool-call reviewer | A second model checking every action before execution | **+89%** cost per ticket (1.81¢ → 3.42¢), no accuracy gain |
| Mandatory sub-agent delegation | Forcing fact-finding to a specialist rather than offering one | **+55%** cost per ticket (1.63¢ → 2.52¢) |
| Verification rituals | Re-looking-up an order after every refund or escalation | **+23%** cost per ticket (1.59¢ → 1.95¢), no accuracy gain |
| "Be extra careful" boosters | Blanket instructions to raise diligence | **+11%** cost per ticket (1.59¢ → 1.77¢) |

Every one of these was, at some point, a reasonable response to an observed failure. The per-tool-call reviewer exists because an earlier model generation took bad actions. The verification ritual exists because an earlier model forgot to re-check state. None of them were wrong when written. They became wrong when the model underneath them got better and nobody went back.

The clearest evidence that this is a real effect rather than a rounding error: Claude Code itself [removed over 80% of its system prompt](https://claude.dev/blog/unhobbling-agent-harnesses/) for Claude Opus 5 and Fable 5, including many fixed rules, with no measurable loss on coding evaluations.

This extends a pattern I wrote about in September, when a Writer preprint showed that [changing only the orchestration layer cut task costs 41% without touching the model](/the-harness-effect-why-orchestration-design-can-matter-more/). That study found elaborate harnesses hurting *weaker* models, which couldn't reliably follow the orchestration contract. Anthropic's data is the mirror image: the same elaborate harnesses now hurt *stronger* models, for the opposite reason. Harness complexity has a window of usefulness on both sides, and the window moves with every release.

## 🧩 The question that sorts them

The genuinely useful contribution is not the list of anti-patterns. It is the sorting rule.

`harness-audit.md` — 205 lines of Apache-2.0 specification — asks exactly one question of every loop limit, tool guard, context manager, and injected reminder in a codebase:

>**"Could the model already know this, or do this, on its own?"**

The answer sorts each component into one of four classes, and the class determines what you are allowed to do with it:

| Class | What it is | Permitted action |
|---|---|---|
| 1 | Guards the model now supplies itself | Removal candidate — one at a time, tested |
| 2 | Per-model settings (delegation, verification, autonomy) | Re-set from the new model's migration notes; **never deleted wholesale** |
| 3 | Measured values (token caps, timeouts, concurrency) | Keep if a measurement exists; otherwise emit "measure" — the audit refuses to invent a replacement number |
| 4 | Facts the model cannot supply itself (elapsed time, permission boundaries, whether a file changed on disk since it was read) | **Keep permanently** |

Class 3 is the one worth dwelling on. The rulebook explicitly declines to guess new values for caps and budgets, emitting a finding that says *measure this* instead. That is unusual restraint for an automated tool, and it is the right instinct: an unmeasured number replaced by a different unmeasured number is not an improvement, it is churn.

## 🛡️ The half that never expires

"Claude Code deleted 80% of its system prompt" is the sentence that will travel, and it is the one most likely to cause damage. The rulebook anticipates this and draws seven hard lines around what stays even when a pattern-match fires.

Deterministic checks stay: tests, validators, schema checks, permission gates, classifiers. Prompt-injection handling stays. Exact command scripts for destructive operations and auth flows stay. Staleness checks — verifying a file hasn't changed on disk since the agent last read it — stay, because that is a fact the model genuinely cannot infer. And a component with a current measured win stays, even when it matches a removal pattern; evidence outranks the pattern.

One rule deserves to be read twice by anyone who maintains a control inventory:

> A safety reviewer whose prompt names no policy — one that just says "block anything unsafe" — is flagged, not removed. Its owner is asked to write the policy down, or confirm it can go.

That is a control-documentation standard arriving through a code-audit tool. A reviewer that cannot name what it enforces is not yet a control; it is an intention. The audit refuses to delete it, because it might be load-bearing, and refuses to bless it, because nobody can say what it does. Anyone who has sat through a model validation review will recognise the posture exactly.

The distinction running underneath all seven rules is the one that matters:

**A control that compensates for a model limitation expires with that limitation. A control that enforces a boundary does not.** The per-tool-call reviewer was the first kind. The permission gate is the second. Most agent control inventories record neither — they record that a control exists, not which kind it is.

## 🔁 A model release is a re-validation trigger

The audit's final step is the part that translates most directly into governance language. It opens by telling the user, in required wording, that the audit did not run their code and has measured nothing about their system — and then sets conditions before any change ships:

- **One finding at a time**, against 20–30 real full-length tasks plus the hardest ones the agent currently fails.
- **Inject the original failure before deleting the guard.** If the suite already passes, add a test that reproduces the exact bug the control was written to stop — then see whether removal brings it back.
- **Score cost per completed task**, summing every call of every sub-agent and retry, and track truncated runs as their own failure class rather than folding them into task failures.
- **Re-audit at every model release.** Each new migration note is a trigger to re-set every per-model setting and re-test every removal.

That second point is a reconstruction of the control's original justification — something most organizations cannot do for controls written two model generations ago, because the failure that motivated them was never recorded as a reproducible test. The rulebook's workaround is `git blame`: find the commit, find the incident, find out which retired model it was about.

Framing a model release as a mandatory re-validation trigger is also the obvious bridge to supervisory expectations. When I wrote about [the GenAI carve-out in SR 26-2](/sr-26-2-s-genai-carve-out-is-the-governance-gap-banks-must-n/), the open question was which existing model-risk machinery transfers to generative systems. Here is a concrete answer: periodic re-validation does, but the trigger is not the calendar. It is the vendor's release notes, which arrive on a schedule nobody inside the institution controls.

And "score cost per completed task" is the same argument I made about [pass rates being an insufficient summary of agent performance](/why-your-agents-pass-rate-alone-isnt-enough/) — now with a vendor publishing its own numbers in cents. The per-tool-call reviewer passed every accuracy check it was ever given. It was failing on an axis nobody was scoring.

## ⚠️ What this does not license

Four limits are worth stating plainly, because the headline invites over-reading.

The benchmark is a toy. Anthropic calls it that twice in its own post — a synthetic support desk, not a production system. The before-and-after audit result (cost down 23%, accuracy up 0.8 points) comes from defects Anthropic **planted itself**, and the post labels it illustrative for that reason. No independent reproduction exists.

The evidence covers frontier Claude models only. Removing a guard that Opus 5.5 no longer needs says nothing about a fallback route to a smaller or open-weight model — which, as the Writer study found, may still depend on exactly the scaffolding the frontier model has outgrown. A harness serving a model *family* inherits the constraints of its weakest member.

The cost deltas are directional, not additive. Each was measured against its own baseline in separate runs; stacking them to claim a combined saving is not supported.

And the word "unhobbling" appears nowhere in Anthropic's post except its title. The body's framing is milder and more honest: harnesses must balance *adding* structure against *getting out of the way*. The re-baselining runs in both directions — the companion prompt rulebook preserves concrete design anti-pattern lists for newer models precisely because vague positive guidance makes them worse.

## 🎯 The governance question this leaves

The reason harness cruft accumulates is not that engineers are careless. It is that removing a control requires an argument, and keeping one requires nothing at all. Every incident adds a rule; no incident ever removes one. The asymmetry is structural, and it is the same asymmetry that produces [oversight regimes that outlive the crises that created them](/new-york-city-got-its-checkbook-back-in-1986-the-watchdog-never-left/).

What Anthropic has supplied is a price for that asymmetry — between 11% and 89% per task, in one measured case a 59-point collapse in completed work — plus a tool that makes the audit cheap enough to run.

What it has not supplied, and cannot, is the organizational answer to the question the audit raises on its first pass: *which model was this written for, and does that failure still reproduce?*

>**Controls that substitute for model capability are versioned artifacts, not permanent policy. If your control inventory cannot say which model each entry was written for, a model upgrade does not retire the obsolete ones — it just stops anyone from noticing they are now pure cost.**

Agent governance has spent two years asking whether a model is safe enough to deploy. The harness around it is now accumulating its own control debt, on its own schedule, with no owner and no expiry date. That is the next inventory someone will have to build.

---

*This post was prompted by [AgentsPulse's detailed review](https://agentspulse.github.io/tutorials/unhobbling-agent-harnesses/) of the playbook and the audit rulebooks. Figures above were verified against [Anthropic's original post](https://claude.dev/blog/unhobbling-agent-harnesses/) and the source of [`harness-audit.md`](https://github.com/anthropics/skills/tree/main/skills/claude-api).*
