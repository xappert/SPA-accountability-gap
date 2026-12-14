# Paper #1 — Research Protocol and Publication Plan

**Working title:** Owner in Name, Developer in Interest: The Strata Property Act's Accountability Gap and the Case for Reform in British Columbia
**Author:** Bhavesh Ratanpal (sole author, ORCID linked)
**Analytical support:** Claude (Anthropic). Disclosed in the AI-use statement; not an author.
**Status:** Draft v0.3, 2026-12-14: research-note scope, submission by June 30, 2027 (changes are in the Decision log)
**Constraints:** hobby project, weekend pace; total cash budget ≤ CAD $450 from start to publication
**Format note:** Internal planning doc. The manuscript itself will be written to the target journal's template.

---

## Part A — Research Protocol

### A0. Objective

The aim is **legislative reform**: evidence that BC should amend the Strata Property Act (SPA) to govern owner-developer conduct after the first AGM.

The paper argues for reform, but it doesn't presume misconduct. The data can show patterns in tribunal records. It can't show intent, so the manuscript never says developers "manipulate" books or "take advantage". Those are allegations and invite a defamation challenge and a desk rejection. The paper uses "accountability gap", "compliance with financial obligations" and "divergent interests".

### A1. Thesis

The SPA defines "owner" to include the owner developer (s. 1). Part 3 imposes developer-specific duties that mostly end around the first AGM. After that, a developer holding unsold lots is an ordinary owner. No statutory mechanism manages the divergence between its interests (low reserve contributions, unclaimed defects, short horizon) and those of long-term owners.

**Central claim:** this accountability gap shows up in BC tribunal records as recurring disputes over owner-developer financial and maintenance obligations. New South Wales has closed parts of the same gap by statute, which makes targeted reform in BC both justified and practical.

### A2. Scope

- **In:** owner developers under the SPA, and related builder entities where the records identify them.
- **Out:** lawyers; crime and security outcomes; retained-share measures that need paid title searches (moved to paper #2, see A3).
- **Jurisdiction:** BC (empirical); NSW (comparative, Part C).

### A3. Hypotheses (v0.2: built on free public data)

Each H0 is "no difference," and each will be pre-registered.

| ID | Hypothesis | Measure |
|---|---|---|
| H1 — Financial focus | BCCRT strata decisions involving an owner developer are more likely to concern financial matters than other strata decisions. Financial matters: interim budget, CRF contribution, money owed, fees, records access. | Proportion of financial-issue decisions, developer-involved vs. all others |
| H2 — Substantiation | Financial claims against owner developers are upheld (in whole or in part) at a higher rate than comparable financial claims in other strata decisions | Claim success rate by group |
| H3 — Timing | Developer-involved disputes concentrate in the first 5 years after the strata plan is registered, which matches the 2- and 5-year warranty windows | Building age at dispute vs. the baseline age distribution of all strata disputes |
| ~~H4 — Drafting~~ | **Deferred to paper #2 (v0.3).** Developer-filed bylaws depart from the Standard Bylaws in developer-favouring ways | — |

**Why this design:** v0.1's predictor (developer share of unit entitlement over time) needed a title search for every lot at several dates. For a 60-lot building that's 180+ searches, which is unaffordable at hobby scale. v0.2 measures the developer's role directly from decision text, which is free.

**Caution on H2:** a higher success rate suggests claims against developers have merit more often. It doesn't prove systematic non-compliance, because owners may only bring strong cases against well-resourced developers. Report it as a limitation.

**Moved to paper #2:** H4 (bylaw drafting, needs paid LTSA documents); retained voting share → warranty claims, CRF, dispute counts; the ADK research agent.

**Paper #1 format (v0.3):** a research note of about 5,000–6,000 words testing H1–H3 on CRT strata decisions from 2022–2026, with a short NSW comparison and reform options.

### A4. Coding scheme (per decision)

- Citation, decision date, strata plan number (if stated), building age at the time of the dispute
- `dev_involved`: owner developer is a party, or the developer's conduct is a material issue (Y/N), plus a quote of the triggering passage
- `issue_type` (multi-select): financial · repairs/maintenance · warranty/defects · governance/meetings · records · bylaws · other
- `spa_sections` cited (e.g. ss. 12–14, 18, 20–23, 72, 92, 103)
- `outcome`: upheld · partly upheld · dismissed · other
- `amount_claimed` / `amount_awarded` (if stated)

Codebook v1 is drafted by Claude and revised by the author. A human second coder double-codes 20% of decisions, blind. Report Cohen's κ.

**Research agent (Google ADK):** screens search hits and pre-codes decisions for the author to confirm or correct. It is evaluated against the author's hand-coded pilot (recall, precision, κ) before use, frozen at a tagged version for M3, and disclosed in the methods. It is never the second coder, and the author makes every final coding decision.

### A5. Data sources and cost

| Data | Source | Cost |
|---|---|---|
| BCCRT strata decisions | CanLII; CRT decisions site | Free. **Check the terms of use before any automated download.** If bulk download isn't allowed, use manual keyword search plus a random sample. |
| SPA, regulations, Standard Bylaws | BC Laws | Free |
| NSW statutes and amendments | NSW Legislation / AustLII | Free |
| Developer-filed bylaws (H4) | LTSA | Deferred to paper #2 (v0.3); no spend in paper #1 |

### A6. Method

1. **Corpus:**
   - Window: decisions issued 2022–2026 (v0.3).
   - (a) All BCCRT strata decisions mentioning "owner developer" or "developer" (keyword search, then manual screening).
   - (b) A random comparison sample of other strata decisions from the same years. Set its size by a power calculation (Claude will compute this before pre-registration).
2. **H1, H2:** compare proportions (chi-square or Fisher's exact test); logistic regression controlling for decision year.
3. **H3:** compare the age distributions (Kolmogorov–Smirnov test), plus a simple histogram.
4. **H4:** deferred to paper #2.
5. **Reproducibility:** public GitHub repository (xappert/spa-accountability-gap) with code, codebook, data dictionary and coded data. Raw decision text, LTSA documents and manuscript drafts are excluded.

### A7. Threats to validity

| Threat | Mitigation |
|---|---|
| CRT decisions are a filtered subset of disputes (settled and withdrawn cases aren't published) | State it as a limitation; frame findings as "in adjudicated disputes" |
| Keyword search misses developer involvement when decisions use the company name only | Second search pass on terms like "first owner", "original owner", "developer's"; report recall on a hand-checked sample |
| Poor build quality drives disputes regardless of governance | Code `warranty/defects` separately, and test H1 with and without defect cases |
| Researcher bias (author in an active strata dispute; founder of NitiCodeAI) | Pre-registration; second coder; see A8 |

### A8. Ethics, conflicts and AI disclosure

- **Competing interests:** declare (1) the author's involvement in an ongoing strata dispute and (2) the author's role as founder of NitiCodeAI.
- **Exclusion rule:** the author's own strata, and any strata in litigation with the author, are excluded. Record this in the pre-registration.
- **Human subjects:** public tribunal decisions and statutes only, so ethics review is most likely not required. Confirm with the target journal's policy.
- **AI use:** keep a running log of Claude's role (literature mapping, codebook drafting, code, editing) and of every research-agent run (date, model version, task, inputs, cost). The author verifies all citations and statistics and makes all coding decisions.
- **Naming:** name a developer only where a public decision does and it's necessary. Never characterise a named developer beyond what the decision found.

### A9. Pre-registration

Register A3–A6 on **OSF Registries** (free) before coding outcome variables.

---

## Part C — Comparative analysis: New South Wales (new in v0.2)

**Purpose:** show that each gap in the BC findings has a working statutory remedy elsewhere. This turns "the problem exists" into "here is what BC can adopt".

| BC gap | NSW mechanism (UNVERIFIED: confirm the section and in-force date against the current statute) |
|---|---|
| Developer-held lots vote as ordinary owner lots | 2023 amendments allowing the value of an original owner's vote to be limited (Strata Legislation Amendment Act 2023) |
| No conflict rule for developer-related parties | "Connected persons" concept (SSMA 2015 s. 7) |
| Developer influence over management | Developer or connected person barred from being strata managing agent for 10 years after registration (SSMA 2015) |
| Defects unclaimed before the warranty ends | Strata building bond and inspection scheme (2% bond; SSMA Part 11 and Regulation Part 8) |

**Output:** a short policy section mapping each BC finding to one reform option. Each option includes what it would cost developers, how it could be avoided, and whether there's NSW evidence on how well it works.

---

## Part B — How a first paper gets from idea to published

### B1. What each platform actually is

| Platform | What it does | What it does *not* do |
|---|---|---|
| **ORCID** | Your permanent researcher ID; collects your outputs in one profile | Doesn't publish, review or index papers |
| **Google Scholar** | Search index; a profile collects your citations | Doesn't publish or peer-review; you can't submit to it |
| **SSRN** | Free preprint server, common in law | Not peer review |
| **OSF** | Pre-registration, data and code hosting | Not a journal |
| **A journal** | Editor screens, then 2–3 anonymous reviewers. The only route to "peer-reviewed" | — |

**How they connect:** journal acceptance → DOI → Crossref updates ORCID once authorised → Google Scholar indexes it → your Scholar profile.

### B2. Venues (v0.2: budget-filtered)

| Rank | Venue | Author fees | Fit |
|---|---|---|---|
| 1 | *Windsor Yearbook of Access to Justice* | **None** (diamond open access) | Publishes empirical CRT studies. Frame the paper around access to justice and tribunal evidence. Doesn't consider manuscripts under review elsewhere. |
| 2 | *Journal of Property, Planning and Environmental Law* (Emerald) | None on the standard (subscription) route; open access optional and paid | Strong strata readership; suits the BC–NSW comparison |
| 3 | *Canadian Journal of Administrative Law & Practice* | Verify | Practitioner audience; good for a follow-up policy piece |
| ✗ | *Canadian Journal of Law and Society* | Gold open access with APCs up to USD 3,550 for authors without an institutional agreement | **Over budget.** Removed unless a fee waiver is confirmed in writing. |

### B3. Process

1. Finalise this protocol
2. Literature map: Claude maps it; you read the key 20–30 papers
3. OSF pre-registration
4. Pilot: 50 decisions to test the codebook and keyword recall
5. Full coding; second-coder reliability
6. Analysis
7. NSW comparative section
8. Draft (Methods → Results → Comparative → Discussion → Introduction → Abstract)
9. Friendly review (strata lawyer and a quantitative reader), plus Claude's hostile-reviewer pass
10. SSRN preprint (check the journal's preprint policy first)
11. Submit: cover letter, competing interests, AI disclosure, data statement, ORCID
12. Peer review → revisions → acceptance → DOI → ORCID / Scholar

### B4. Roles

| Task | You | Claude |
|---|---|---|
| Thesis, hypotheses, final claims | Own | Challenge and stress-test |
| Literature | Read and judge key papers | Map the field, summarise, flag gaps |
| Citations | **Verify every one** | Suggest candidates only (marked UNVERIFIED) |
| Coding | Final calls; recruit the second coder | Draft the codebook; pre-code |
| Analysis | Review and understand every model | Write and run code; explain output |
| Writing | Write or rewrite all final text | Outline, draft, edit |
| Submission and reviewer responses | Own | Draft response letters for your edit |

### B5. Timeline (v0.3: research note, 6 h every weekend, Sat and Sun 1–4 pm)

Dates are when each milestone finishes at the **high** hour estimates (`analysis/capacity.py`). Slack to June 30 is about 6 hours, one weekend.

| Milestone | Done by | Cumulative hours |
|---|---|---|
| M1 Setup | Sun Jan 17, 2027 | 30 |
| M2 Pilot and pre-registration | Sun Feb 28, 2027 | 64 |
| M3 Data | Sun Apr 11, 2027 | 100 |
| M4 Analysis (H1–H3) | Sun Apr 25, 2027 | 112 |
| M5 NSW comparison | Sun May 2, 2027 | 120 |
| M6 Draft and friendly review | Sun Jun 13, 2027 | 156 |
| M7 Submission | Sun Jun 20, 2027 (target: by Jun 30) | 162 |
| Peer review and publication | H2 2027 onward | — |

### B6. Budget (CAD, cash only)

| Item | Cost |
|---|---|
| CanLII, CRT decisions, BC Laws, NSW legislation, OSF, SSRN, ORCID, Python, Zotero | $0 |
| LTSA bylaw documents | $0 (H4 deferred) |
| Second-coder thank-you (gift card) | $100 |
| Journal fees (Windsor Yearbook or JPPEL subscription route) | $0 |
| Research agent | $0 (deferred) |
| Contingency (fee changes, one extra document batch) | $60 |
| **Total** | **~$160** (cap $450) |

Excluded: the Claude subscription (already paid), and conference travel (present virtually or skip).

---

## Open decisions

1. Confirm CanLII / CRT terms allow automated collection. If not, design the corpus around manual search.
2. Second coder: who? (A law student or a strata council member outside the author's building)
3. Confirm each NSW provision against the current statute

## Decision log

| Date | Decision | Reason |
|---|---|---|
| 2026-12-09 | Scope narrowed to developer-builders; lawyers out | Sharper argument and audience |
| 2026-12-09 | Paper's objective is SPA reform; NSW comparative section added (Part C) | A problem-only paper invites "so what?"; NSW shows working remedies without the author proposing a product |
| 2026-12-09 | Hypotheses rebuilt on free tribunal data (H1–H4); retained-share hypotheses moved to paper #2 | Title searches for retained share are unaffordable under the ≤ $450 budget |
| 2026-12-09 | Language rule: no "manipulation" or intent claims | The data can't show intent; reduces legal and reviewer risk |
| 2026-12-09 | Primary venue changed from CJLS to the Windsor Yearbook; CJLS removed | CJLS charges APCs up to USD 3,550; the Windsor Yearbook charges no fees |
| 2026-12-09 | Friendly review targeted for mid to late Q3 2027 | Hobby pace, weekends |
| 2026-12-14 | Research assistant: NotebookLM (sources) + Claude project (analysis, drafting); 4-hour time box (#23); setup guide in `docs/research-assistant.md` | Free, ready now; ADK agent stays deferred to paper #2 |
| 2026-12-14 | Scope: research note (~5–6k words), H1–H3 on 2022–26 CRT decisions, short NSW section. Target: **submitted** by June 30, 2027; publication after peer review. Weekend blocks raised to 6 h (Sat and Sun 1–4 pm). H4, the ADK agent and LTSA spend deferred to paper #2 | Fits capacity: 111–158 h needed vs 168 h available |
| 2026-12-14 | Author's target moved to end of H1 2027, with 4–5 h every weekend (Sat and Sun afternoons, holidays included). Capacity check (`docs/schedule.md`): full scope needs 193–278 h vs 112–140 h available by Jun 30, so scope reduction is required | Hobby capacity is the binding constraint; publication itself follows peer review and lands after submission |
| 2026-12-09 | No human research assistant. A Google ADK research agent screens, pre-codes and checks citations; the second coder stays human; agent usage capped at $50 | Fits weekend pace and budget; an author-built agent can't provide independent reliability |
| 2026-12-09 | Public GitHub repo for tracking (issues) and research files; raw sources and manuscript drafts excluded | Transparency and reproducibility; protects publisher terms and blind review |
