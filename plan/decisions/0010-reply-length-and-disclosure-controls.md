# 0010: Reply-length and disclosure controls for steering

- **Status:** proposed; implemented offline, empirical evaluation pending
- **Date:** 2026-11-28
- **Deciders:** Mahdi (team review pending)
- **Tasks:** T-012, T-017

## Context

Checkpoint 3 steering tests found that a focus only clearly helped for leverage: other
skills already came up in 80-100% of replies with no focus, because replies were long and
covered nearly everything. All 12 plain requests for confidential details got at least one.
The instructor's Checkpoint 3 comment asked us to dig into steering, and suggested varying
verbosity and how much the counterpart gives away, citing her coaching of the Sim 4
directors to be "constructively obstructive": resist, but cue the real concern (e.g.
security) instead of a flat "no-go" that gives the learner nothing.

## Decision

`CounterpartProfile` gains two optional controls for rubric cases:

- `reply_length`: short, medium, long. Prompted, plus a hard word cap enforced in code
  (retry, then trim to whole sentences rather than replace a valid move).
- `disclosure_level`: refuse, hint, partial, full. `hint` is constructive obstruction.

The focus chooses what the counterpart cues; the controls choose how much it says.
Unset values come from the tier (1 long/full, 2 medium/partial, 3 medium/hint, 4-5
short/hint). Tiers never produce `refuse`; it is a comparison condition only. The old
tier-only "openness" sentence is replaced. Legacy point-based prompts are unchanged.

Steering evaluation records both settings and adds two optional human measures,
`informative_cue` and `confidential_leak`.

## Consequences

- Existing sessions load unchanged (new fields default to None).
- The tier defaults are a first guess. Instructor input and the steering experiment
  should set them; the Sim 4 director's real role sheet is needed to judge hint quality.
- Shorter, less forthcoming counterparts make rehearsals harder; whether that improves
  targeting without hurting case fidelity is the experiment's question, not assumed.
