---
id: T-050
title: UI polish: restrained professional look and a scannable Prepare page
status: done
milestone: M1
workstream: app  # cases | counterpart | feedback | profiling | app | study | analysis | infra
owner: yash
depends_on: [T-048]
---

## Goal
Make the app look like a serious professional tool rather than a generated prototype, and
make the Prepare page usable by a person: the brief is split into a few short views with
clear structure instead of one long scroll of bullet cards.

## Context
Requested by Yash on 2026-11-29 ("get away from the vibe coded looking app style", "parts
of this are massive lists of bullets not separated into sections", "the entire preparation
screen UI should be improved"). Visual reference: the restrained, editorial look of
professional AI tools such as Harvey (monochrome ink on warm paper, serif display type,
hairline rules, no shadows). Reference only: no copied branding or assets. Builds on T-048;
design guide in `docs/ui.md`. Behaviour, data and guardrails unchanged.

## Acceptance criteria
- [x] Design tokens: ink primary instead of green, serif display headings, hairline borders,
  small radii, no shadows (`.streamlit/config.toml`, `app/assets/style.css`)
- [x] Prepare: compact header with role metadata; "Up next" bar; brief split into three
  views (At a glance, Facts and interests, Your moves); role sheet as its own tab
- [x] Brief lists rendered as structured rows: bold lead-ins, grouped hold/give/push
  trade-offs, hypotheses with what to test, numbered questions and opening steps
- [x] Training plan as one list instead of five separate cards
- [x] Progress shows an empty state instead of an empty table when nothing is finished
- [x] Information hiding unchanged (counterpart sheet never on Prepare); offline tests pass
- [x] `docs/ui.md` updated (tokens, structured-list helpers, Prepare views)
- [x] Checked in a browser at desktop width (real Sim 4 brief)
- [ ] Checked at phone width (~390px)
- [ ] Rehearse, Feedback and Real negotiation reviewed with finished sessions (theme applies; layouts unchanged)

## Log
- 2026-11-29: Created. Numbered T-050 because T-049 (Checkpoint 3 checks) is in a local stash.
- 2026-11-29: Implemented on branch t-050-ui-polish (uncommitted). Theme: ink primary,
  Source Serif 4 display type, hairline rules, no shadows, 6-8px radii, ink logo. Prepare:
  header with You play / Across the table / Type; Up next bar (session k of 5, Customize +
  Start side by side); brief in three views (At a glance: situation, numbered opening steps,
  checklist; Facts and interests; Your moves: numbered questions, Hold firm / Can give /
  Push for columns, pitfalls); role sheet moved from an expander to its own tab; training
  plan as one panel. Progress: empty History shows an empty state, not an empty table.
  New helpers in app/style.py (lead_in, hypothesis, sentences, rows_html, groups_html,
  doc_section_html) checked against the saved Sim 4 brief. Tests: 197 pass offline (2 new),
  ruff clean. Not verified: phone width (Chrome would not resize the window); Rehearse and
  Feedback with finished sessions (none on this machine). No API calls made.
- 2026-11-29: Second pass after Yash's screenshot ("boxes and the text alignment within
  them look weird"). Causes and fixes: Streamlit's -1rem margin on markdown blocks pushed
  text into card bottom padding (reset inside `st-key-card*` panels); the ink accent was an
  inset shadow on a rounded box, so it curved at the corners (removed, also on callouts,
  which are now plain bordered boxes); header facts wrapped unevenly (now one ruled strip
  with dividers); segmented controls restyled as a quiet track with a raised selected
  option (also applies to "Who speaks first?"). Checked Prepare and Rehearse at desktop width.
- 2026-11-29: Yash approved the look; committed and pushed to branch t-050-ui-polish (no PR
  yet). Open: phone-width check; Rehearse/Feedback with finished sessions; team review.
- 2026-11-29: Merged into main at Yash's request. Still open: phone-width check, Rehearse/Feedback with finished sessions, team review (Mahdi, Vincent).
