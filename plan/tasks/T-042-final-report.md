---
id: T-042
title: Final report
status: in-progress
milestone: M4
workstream: analysis
owner: unassigned
depends_on: [T-040, T-041]
---

## Goal
The final write-up.

## Context
Structure from the course guidelines; reuse docs/results/*.md.

## Acceptance criteria
- [ ] Draft reviewed by all three
- [ ] Submitted

## Log
- 2026-10-28: Added a brief implementation and preliminary-evaluation section to docs/report.tex, covering completed features, sim3 design, offline diagnostics, live gains and paired comparisons. Explicitly distinguishes practice-plus-coaching gains from coaching's unidentified causal effect and preserves the limits from inferred utilities, eight personas, runtime repairs and absent human validation. Team review and submission remain pending.
- 2026-10-28: Introduced the implemented cost-weighted UCB focus rule and greedy, uniform-random and no-focus comparison baselines in the methods, before the learning objective. Defines deficit, uncertainty, costs and opportunities; makes explicit that greedy also updates, all groups receive feedback, and selected kappa=0 makes UCB and greedy identical on the same observations.
- 2026-10-28: At the user's request, shortened the policy/baseline explanation to four plain-language sentences, retaining the selection factors, uncertainty distinction, shared feedback/difficulty and selected kappa=0 equivalence.
- 2026-10-28: Simplified the paragraph further to the user's requested wording, explaining uncertainty as extra priority for areas we know less about and removing the methods tuning sentence. The results still disclose the selected zero bonus; the policy does not add random noise.
- 2026-10-28: Rewrote the implementation as one connected paragraph explaining controlled bargaining, replay-based feedback and how observations guide the next rehearsal. Preserved the prior-update and deadline implementation distinctions in a footnote instead of a feature list.
- 2026-10-28: At the user's request, removed the offline-results and interpretation paragraphs from the short report, rewrote the design around Simulation 3 materials and eight sampled LLM personas tested under all four mechanisms, and renamed Live results to Results. Added next steps retaining the formalism while exploring coach policies based on observed learning gains. Detailed diagnostics remain in docs/results/sim3_evaluation.md.
- 2026-10-28: Rephrased the performance definition to use "G as the average score" as requested.
- 2026-10-28: Added iteration on the coach's system prompts as a possible next step for improving feedback clarity and usefulness.
- 2026-10-28: Removed confidence-interval and bootstrap references from the short report's prose and table at the user's request; mean gains and the underlying detailed evaluation artifacts are unchanged.
- 2026-10-28: Reworded the policy comparison to explicitly describe differences in mean G gain, using the user's requested phrasing.
- 2026-10-28: Explained that the zero uncertainty bonus was a tentative development choice because it maximized simulated error-cost reduction, making adaptive and greedy the same rule in this evaluation.
- 2026-10-28: Connected the modest differences in mean G gain across policies to future system-prompt iteration and other ways to improve the performance metric, without claiming that the measured means were identical.
- 2026-11-18: Revised report Section 1 at the user's request around three negotiation teaching profiles, focusing on institutional conflict and coordination in Simulations 3 and 4. Defined the six agreed skills, contextual opportunities, graded observations, a proposed Dirichlet belief extension with a binary Beta alternative, and separate process/constraint/outcome measures. Made diagnosis, steering, and feedback validation against human annotations primary. Added a historical-results clarification and repaired the obsolete model reference in Section 2; numerical results are unchanged. Validated: warning-free LaTeX compilation and visual layout review; 146 offline tests passed (1 deselected); Ruff and task-board checks passed. Proposed follow-up decision record: agree the case rubric, opportunity annotation, belief-update, and steering contracts before changing runtime schemas or evaluation code. Team review and submission remain pending.

- 2026-11-18: At the user’s request, restored the original compact six-part exposition while retaining the institutional categories/examples and necessary evaluation changes. Replaced the proposed Dirichlet/ordinal extension with continuous 0–1 effectiveness and the existing Beta filter using fractional evidence. Preserved user wording and commented paragraph, plus historical experimental results. Report compiles without warnings (5 pages). Runtime implementation and decision 0009 now match; 164 offline tests passed (1 live test deselected), Ruff and diff checks passed. Instructor review, human validation, team review and submission remain pending.
- 2026-11-18: Moved docs/report.tex to docs/checkpoint3/checkpoint3.tex and rewrote it as the 4-page Checkpoint 3 report: case-specific research question, six-skill rubric table and scoring procedure, Simulation 4 experience, planned human-grounded evaluations (diagnosis, steering, before-and-after study vs a general-purpose chatbot group); removed the LLM-persona results. Added docs/checkpoint2/checkpoint2.tex.
- 2026-11-29: Final presentation: docs/final/final_presentation.pptx, 13 slides with speaker notes (~7.5-8 min). Covers design, labeling and steering per the instructor's Checkpoint 3 comment; numbers from the Checkpoint 3 paper. Two app slides use screenshots of a demo Sim 4 round (learner messages scripted by us, difficulty 4) on the T-050 UI. Steering-control results not yet run; slide 9 presents the experiment as a plan. User approved committing the Sim 4 screenshots.
