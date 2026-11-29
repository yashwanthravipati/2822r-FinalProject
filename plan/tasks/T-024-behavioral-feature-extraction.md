---
id: T-024
title: Behavioral feature extraction
status: done
milestone: M2
workstream: profiling
owner: mahdi
depends_on: []
---

## Goal
Per-session behavioral features shared by profiling, curriculum, and the study analysis.

## Context
First-offer extremity, who anchored first, concession count, size, and timing, reciprocity, questions asked, information disclosed, agreement efficiency (logrolling), surplus over walk-away value, impasse.

## Acceptance criteria
- [x] extract_features(session, case) -> dict
- [x] Works on human-vs-human sessions too
- [x] Unit tests

## Log
- 2026-10-25: MVP branch: profiling/features.py + error flags; real sessions without turns get outcome features only.
- 2026-10-28: Reimplementation in progress against new-spec/report: exact feasible
  surplus reward, six opportunity detectors, case-scoped facts, fixed tagging rubric,
  discounted Beta beliefs, cost-weighted UCB/baselines, profile UI with credible intervals,
  and visible 20-user-move deadline. Replaces heuristic skill scores. Source-document
  discrepancies and remaining integration are recorded in decision 0008.

- 2026-11-18: Added prefix-only opportunity assessment with continuous 0–1 scores, exact evidence validation, atomic persistence, stale-assessment rejection and overlap deduplication. Empty-text formal actions have canonical evidence text. Added diagnosis metrics against human reference annotations; no real annotation dataset has yet been evaluated.

- 2026-11-18: Pre-push wiring audit verified setup, institutional rehearsal, persisted commitments, assessment, feedback, Beta profiles and curriculum. Added a scripted UI integration test that clicks Assess skills, persists all six scores, checks the fractional Beta mean and launches the recommended leverage-focused rehearsal. No live API or human-validation claims.
- 2026-11-28: Status cleanup (T-044): all acceptance criteria were already ticked; user confirmed done.
- 2026-11-29: Scorer reliability fix: Checkpoint 3 saw 11 of 36 assessment runs fail validation. assess_session now checks each learner turn as it arrives (coverage, duplicates, verbatim quotes, hindsight, schema errors) and re-asks with the specific problems, up to 3 attempts per turn; the session is still committed only if every turn passes. New offline test covers paraphrased quotes, a schema error, and a missing skill. 196 tests pass. Not yet re-run live on the 12 Checkpoint 3 test pairs.
