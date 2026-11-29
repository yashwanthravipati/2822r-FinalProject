---
id: T-012
title: Behavior dials to prompt conditioning, and curriculum tiers
status: in-progress
milestone: M1
workstream: counterpart
owner: mahdi
depends_on: []
---

## Goal
Each dial produces a distinct, recognizable behavior, and the five tiers form a sensible difficulty ladder.

## Context
profiles.py has tier presets, sample_profile() (domain randomization), and a first describe() that bands each dial into one instruction.

## Acceptance criteria
- [ ] Richer per-dial instructions, with examples for anchoring, disclosure, and bluffing
- [ ] Tier definitions agreed by the team
- [x] Dials documented in docs/architecture.md

## Log

- 2026-11-18: Added six contextual focus instructions and conversational opportunities for rubric cases. Counterpart prompts project own-role sources, preserve authority, and omit invented numeric economics. Offline institutional counterpart is explicitly a placeholder. Scripted tests verify prompt isolation; empirical steering adherence remains pending.
- 2026-11-28: Added reply_length (short/medium/long, code-enforced word caps 50/100/180 with retry then sentence trim) and disclosure_level (refuse/hint/partial/full; hint = instructor's 'constructively obstructive') to CounterpartProfile for rubric cases, with tier defaults in rubrics.TIER_STYLE (tiers never refuse). Replaces the tier-only openness sentence. steering_responses records settings and word counts; SteeringRating adds informative_cue and confidential_leak; evaluate_steering groups by focus and controls. 20 new offline tests (195 pass). Decision 0010 proposed. Open: live steering experiment (cost estimate first), real Sim 4 director sheet, team agreement on tier defaults.
