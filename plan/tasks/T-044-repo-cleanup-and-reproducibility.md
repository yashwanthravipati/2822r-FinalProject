---
id: T-044
title: Repo cleanup and reproducibility
status: in-progress
milestone: M4
workstream: infra
owner: mahdi
depends_on: []
---

## Goal
Someone else could rerun our experiments from the README.

## Context
See plan/PLAN.md.

## Acceptance criteria
- [ ] Experiments reproducible from scripts
- [x] Dead code removed
- [ ] Participant data archived or deleted as consent requires

## Log
- 2026-11-28: Cleanup pass: removed unused UI helpers text_card/progress and their CSS, fixed stale report.tex reference in profiling/belief.py, brought README layout and CLAUDE.md code map up to date (all modules and scripts), deleted outdated docs/HANDOFF-MVP.md, closed T-021/T-024/T-025/T-027. Vulture found no other dead code (remaining hits are pydantic fields/validators or intentional). Experiment reproducibility and participant-data archiving remain open.
