# Instructions for Claude in this repository

This is a public research repository for a sole-authored academic paper. `docs/protocol.md` is the source of truth for the thesis, hypotheses, method, budget and timeline. Read it before changing anything substantive, and record decisions in its Decision log.

## Where files live

- **This repo (public):** protocol, codebook, coded data, analysis code, AI-use log. The author syncs it to a local clone on Windows.
- **Author's private research folder (outside this repo, not synced to GitHub):** manuscript drafts, raw decision text, LTSA documents, correspondence, notes on outreach. Anything that fails the rules below goes there, never here.

## Rules

- Never commit decision text, LTSA documents, anything under `data/raw/`, or manuscript drafts.
- Never commit anything about the author's own strata or personal dispute.
- No claims of developer intent ("manipulate", "take advantage", "abuse"). Use "accountability gap", "divergent interests", "compliance with financial obligations".
- Never invent citations, cases, statistics or data. Mark unverified references UNVERIFIED.
- Respect CanLII and CRT terms of use. No automated downloading unless the terms allow it.
- Every cash cost must fit the protocol's budget table (total CAD $450 or less).
- Add a row to `docs/ai-use-log.md` for each substantive piece of AI assistance.
- Analysis code is Python. Keep it reproducible from `data/` with no manual steps.
- Track work as GitHub issues, using the existing milestones and labels.
