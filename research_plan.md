# Research Plan — Energy-Anchored Compute Token (EACT)

**Author:** Erhan Şenlik, Hacettepe University, Chemical Engineering Department

*Version 1.0 — 2026-09-23. Supersedes the work plan logged in `is_akis_defteri.md` on 2026-09-23 where they conflict; earlier plan items are retained and cross-referenced.*

## 0. Scope decisions (from the author)

- **Unit of account:** energy. Tokens of different models are not homogeneous, but all require energy to produce; the common unit is therefore inference energy (Wh or kWh).
- **Legal/regulatory analysis:** out of scope for this manuscript (former items B9 and `model_tasarimi.md` §4 are deferred, not deleted).
- **Cost dynamics:** energy cost, energy-per-token and overhead parameters may change daily, monthly, or upon a discrete system change (new model, hardware, energy contract).
- **Aim:** propose a new idea and defend it academically.
- **Language:** all written outputs in academic English.

## 1. Research question

Can the price of LLM inference be anchored to a physically measurable quantity (energy), such that a tokenized compute claim retains stable value in energy terms while efficiency gains are passed transparently to holders, and how does such a scheme compare with fixed list pricing (R1), spot pricing (R2), and user-participatory uniform-price auctions (R5)?

## 2. Phase 1 — Systematic literature review (2021–2026)

**2.1 Sources.** Scopus (institutional access verified 2026-09-21), Web of Science, IEEE Xplore, ScienceDirect; arXiv and SSRN via open web for preprints (not in the library list).

**2.2 Draft search string** (Scopus syntax; adapted per database):

```
( "large language model*" OR LLM OR "AI inference" OR "GPU comput*" OR "cloud comput*" OR "compute market*" )
AND ( pricing OR "price mechanism" OR auction OR "market design" OR "unit of account" )
AND ( tokeni?ation OR "crypto* token" OR blockchain OR "energy-backed" OR "energy-denominated" OR "energy-based pricing" )
AND PUBYEAR > 2020
```

Secondary queries: (i) energy-backed / energy-denominated currencies and units of account; (ii) decentralized physical infrastructure networks (DePIN) for compute; (iii) measurement of energy per token in LLM inference (source for parameter e_{m,i}).

**2.3 "Highest impact" (to be confirmed).** Journals ranked Q1 in JCR (Journal Impact Factor) or in the top 10% by Scopus CiteScore within their subject category; within those, articles ordered by citation count. Preprints included only for the novelty check, not as impact evidence.

**2.4 Inclusion / exclusion.** Include: peer-reviewed articles and major conference papers, 2021–2026, English, addressing pricing or tokenization of compute, AI services, or energy-anchored value. Exclude: opinion pieces, white papers without method, purely legal analyses (out of scope).

**2.5 Procedure constraints.** Record-by-record screening only; no bulk export or systematic downloading (library terms of use).

**2.6 Outputs.** (a) Source table: reference, venue, quartile, year, method, similarity to the EACT claim (0 = unrelated … 3 = same claim); (b) gap statement; (c) list of venues that publish on the topic.

## 3. Phase 2 — Target journal selection

**Criteria:** (1) scope fit — at least two related articles published 2021–2026 (from Phase 1); (2) impact — Q1 / top-10% CiteScore; (3) accepts conceptual models supported by simulation; (4) review time and open-access/APC terms.

**Hypothesised candidates (unverified; to be confirmed or rejected by Phase 1):** Management Science; Information Systems Research; Journal of Management Information Systems; Decision Support Systems; Electronic Commerce Research and Applications; Financial Innovation; Technological Forecasting and Social Change; Energy Economics; Applied Energy; IEEE Transactions on Cloud Computing.

**Output:** ranked shortlist of 3 journals with justification; the manuscript format follows the first choice.

## 4. Phase 3 — Model and simulation (reframed around EACT)

- Formalise EACT: usage cost J_r = (1/E_0) Σ_i n_{r,i} e_{m,i}(t); fiat price P(t) = E_0 · c(t) · (1 + μ(t)); parameter revision schedules.
- Integrate EACT with existing regimes R1, R2, R5 (`sim_tur2.py`), using a common cross-regime metric (pending decision A1).
- Pending decisions carried over: A1 common metric; A2 unannounced list-price changes in R1; A3 R2 cap and provider asks; A4 0/0 warning fix.
- Calibration of e_{m,i} and c(t) from sources found in Phase 1.
- Extensions only if raw results warrant: sensitivity, strategic bidding, provider entry/exit, multiple seeds.

## 5. Phase 4 — Manuscript (LaTeX, target-journal template)

Introduction; related work (from Phase 1); model; simulation design; results; limitations and untested conditions; conclusion. The contribution/novelty statement is written only after Phase 1 is complete.

## 6. Order of execution

Phase 1 → Phase 2 → Phase 3 → Phase 4. Each step is one small task per session turn; decisions requiring author approval are raised before execution.
