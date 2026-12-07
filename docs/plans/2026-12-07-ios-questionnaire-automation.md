# iOS Questionnaire Automation Implementation Plan

**Goal:** Guide authorized USB questionnaire sessions without guessing facts or silently submitting.

**Architecture:** Keep the live procedure in Markdown and the offline decision aids in pure Python. Device identifiers, page captures, credentials and session handles do not belong in the repository.

1. Write synthetic pressure cases under `ios-questionnaire-automation/evals/`. Walk them without the new guide; record gaps. Write failing unit tests for host diagnosis, item guidance and candidate selection.
2. Add a thin `SKILL.md` and references for environment, answer strategy, authorization and the 浙里办 flow. Detail the transition after a tap separately from the decision before it.
3. Implement `scripts/diagnose.py` and `scripts/observe.py`. Neither opens a device session. Add the skill to both README tables.
4. Replay the scenarios, run `python3 -B -m unittest discover -s ios-questionnaire-automation/evals -v`, check syntax, links, repository verifier, diff and sensitive identifiers. Publish a feature PR against `main` and check its review/CI status.
