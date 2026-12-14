# Research assistant: NotebookLM + Claude

**Decision (2026-12-14):** NotebookLM (now also called Gemini Notebook) holds the source library and answers questions grounded in it. The Claude project "Research: BC Strata Governance" handles analysis, statistics, drafting and challenge. The ADK agent (#21) is deferred to paper #2.

**Time box:** 4 hours, tracked in #23. Stop at 4 hours even if it isn't polished.

## Division of work

| Task | Tool |
|---|---|
| "What does source X say about developer control / turnover / defects?" | NotebookLM |
| Finding where a claim appears in the sources, with the passage | NotebookLM |
| Literature notes and the gap statement | NotebookLM → notes exported to the private folder → Claude for critique |
| Hypotheses, codebook, statistics, analysis code | Claude (this repo) |
| Drafting and hostile review | Claude |
| Final reading and verification of every citation | **The author** |

## Setup (about 2–3 hours)

### 1. Account (5 min)
- Open notebooklm.google.com and sign in.
- Use **one** Google account for all research notebooks, and note which one in the private folder README. A Workspace account may have different data-handling terms and limits from a personal one; check which applies before uploading.
- Free plan limits: 50 sources per notebook, about 500,000 words or 200 MB per source. That is enough for paper #1.

### 2. Notebook 1: "SPA Paper 1 — Law" (30 min)
Primary legal sources only. **Full list with links: `docs/notebooklm-sources.md`.**
- [ ] Strata Property Act, SBC 1998, c. 43 (BC Laws: add as a website URL, or save as PDF)
- [ ] Strata Property Regulation, including the Standard Bylaws schedule (BC Laws)
- [ ] Homeowner Protection Act and the home warranty regulation (BC Laws)
- [ ] Real Estate Development Marketing Act (BC Laws)
- [ ] NSW Strata Schemes Management Act 2015 and the Strata Schemes Management Regulation 2016 (NSW Legislation)
- [ ] NSW Strata Legislation Amendment Act 2023 and Strata Schemes Legislation Amendment Act 2025 (NSW Legislation)
- [ ] BC and NSW government plain-language pages (see the sources list)

Name each source with a prefix, e.g. `LAW-BC-SPA`, `LAW-NSW-SSMA-2015`, so citations are easy to read.

### 3. Notebook 2: "SPA Paper 1 — Literature" (60–90 min)
- [ ] Upload the candidates in `docs/notebooklm-sources.md` (about 15) as you find them (open-access copies, SSRN, library access).
- [ ] Name each source `LIT-<FirstAuthor>-<Year>`, matching `docs/literature-map.md`.
- [ ] Keep the PDFs themselves in the private folder (`raw-sources/literature/`), not in this repo.

### 4. Configure the chat in both notebooks (15 min)
In the notebook's chat settings, choose a custom goal or style and paste:

> You are a research assistant for an academic research note on British Columbia strata governance: whether the Strata Property Act's treatment of owner developers as ordinary owners after the first AGM leaves an accountability gap. Answer only from the uploaded sources. Cite the source and passage for every claim. If the sources don't answer the question, say so plainly; never fill gaps from general knowledge. Distinguish what a source states from what it implies. Use neutral language: no claims about anyone's intent. Keep answers short and precise.

### 5. A standard way of working (15 min to try)
- Ask one question at a time. Save useful answers as notes.
- Before using an answer in the paper, open the cited passage and read it in the original.
- Weekly: export the notes (copy into a Markdown file) into the private folder, `notes/notebooklm/`.
- Bring the exported notes to the Claude project for critique and synthesis.

### 6. Connect NotebookLM to Claude (optional, 30–60 min, only if it works)
A third-party source reports a free public-preview "Gemini Notebook API" with a remote MCP server (November 2026). **UNVERIFIED:** check Google's developer documentation first.
- [ ] Confirm the API and MCP server exist, what they cost, and their terms
- [ ] If yes: add the MCP server URL as a custom connector in Claude (Settings → Connectors), authorise with the same Google account, and test one question from the Claude project
- [ ] If not, or if it takes more than 60 minutes: skip it. Exporting notes to Claude works fine.

## What never goes into NotebookLM
- CRT decision text, until #1 confirms the CanLII and CRT terms allow uploading it to a third-party AI tool
- LTSA documents
- Anything about the author's own strata or any personal dispute
- Manuscript drafts (keep these in the private folder and the Claude project)

## Done when
- Both notebooks exist with sources named to the convention
- The chat instruction is set in both
- One test question answered with a correct citation you checked in the original
- The MCP connection is working or deliberately skipped, with the reason noted in #23
