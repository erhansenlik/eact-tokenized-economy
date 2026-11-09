# Journal Selection (Phase 2)

**Author:** Erhan Şenlik, Hacettepe University, Chemical Engineering Department

*2026-09-23. The metrics are Scopus CiteScore 2025 values and the best subject-category percentile, read from the Scopus source pages through Hacettepe institutional access on 2026-09-23. Author-guideline requirements are summaries retrieved with a web-fetch tool. ScienceDirect blocked the in-app browser, so the guideline pages are not held as full copies.*

## 1. Candidate metrics

| Group | Journal | Publisher | CiteScore 2025 | Best percentile |
|---|---|---|---|---|
| Energy | Joule | Cell Press | 50.4 | 99 |
| Energy | Advances in Applied Energy | Elsevier | 26.6 | 99 |
| Energy | **Applied Energy** | Elsevier | 22.1 | 98 |
| Energy | Energy Economics | Elsevier | 21.8 | 99 |
| Energy | IEEE Transactions on Smart Grid | IEEE | 21.5 | 96 |
| Energy | Energy Policy | Elsevier | 19.3 | 97 |
| Technology / IS / economics | **Technological Forecasting and Social Change** | Elsevier | 30.5 | 99 |
| Technology / IS / economics | Information Processing and Management | Elsevier | 16.8 | 98 |
| Technology / IS / economics | Information Systems Research | INFORMS | 13.8 | 96 |
| Technology / IS / economics | Financial Innovation | Springer | 13.7 | 96 |
| Technology / IS / economics | Decision Support Systems | Elsevier | 13.5 | 99 |
| Technology / IS / economics | Journal of Management Information Systems | Routledge | 12.3 | 90 |
| Technology / IS / economics | Electronic Commerce Research and Applications | Elsevier | 12.0 | 91 |
| Computing | **Future Generation Computer Systems** | Elsevier | 17.0 | 98 |
| Computing | Blockchain: Research and Applications | Zhejiang University | 15.7 | 96 |
| Computing | IEEE Transactions on Cloud Computing | IEEE | 13.9 | 95 |
| Computing | Sustainable Computing: Informatics and Systems | Elsevier | 13.2 | 94 |
| Computing | IEEE Transactions on Services Computing | IEEE | 12.9 | 93 |
| Computing | IEEE Transactions on Sustainable Computing | IEEE | 8.7 | 96 |
| Computing | Frontiers in Blockchain | Frontiers | 5.1 | 82 |

Management Science and *Energy* could not be resolved to a unique Scopus source ID with the title query used, so they have no metrics above.

## 2. Primary target per group and rationale

| Group | Primary | Why | Alternates |
|---|---|---|---|
| Energy | **Applied Energy** | Q1 (98th percentile). Publishes AI/data-centre energy and electricity-price work. The empirical core (energy-implied prices, electricity index, training energy cost) fits. | Energy Economics, Advances in Applied Energy |
| Technology / IS / economics | **Technological Forecasting and Social Change** | Highest CiteScore of the group (99th percentile). Accepts conceptual models with empirical evidence and scenarios; covers commoditisation of AI compute and social distribution of efficiency gains. | Decision Support Systems, Financial Innovation |
| Computing | **Future Generation Computer Systems** | 98th percentile. Covers distributed and decentralised compute markets and system design (metering, oracle, mechanisms). | IEEE Transactions on Cloud Computing, IEEE Transactions on Sustainable Computing |

Joule was not chosen: the manuscript's physical measurement contribution is secondary, and it builds on a Joule article (Oviedo et al. 2026) rather than extending it.

## 3. Requirements applied (from the guidelines)

| Requirement | Applied Energy | TFSC | FGCS |
|---|---|---|---|
| Abstract | ≤ 250 words | ≤ 250 words | ≤ 250 words |
| Highlights | 3–5, ≤ 85 characters each | 3–5, ≤ 85 characters each | 3–5, ≤ 85 characters each |
| Keywords | 1–7 | 1–7 | 6–10 |
| Length | not stated | not stated | ≤ 18 pages incl. figures, tables and references |
| References | any consistent style; numbered used | any consistent style; author-year used | numbered |
| Data | deposit and cite (Option C) | deposit and cite; data statement | deposit and cite (Option C) |
| Generative AI | declaration required | declaration required | declaration required |

## 4. Drafts produced

The three drafts share `manuscript/common/*.tex` (related work, model with Propositions 1–2, energy accounting, data, results, simulation, Türkiye costs, limitations, declarations). Each has a journal-specific title, abstract, keywords, highlights, introduction, discussion and conclusion.

| Folder | Class | Abstract words* | Highlights (chars) | Pages (preprint, 12 pt) |
|---|---|---|---|---|
| `manuscript/applied_energy/` | elsarticle 3p, numbered | 243 | 72, 67, 74, 70, 65 | 14 |
| `manuscript/tfsc/` | elsarticle 3p, author-year | 246 | 70, 64, 64, 65, 67 | 14 |
| `manuscript/fgcs/` | elsarticle 3p, numbered; adds a System architecture section | 242 | 69, 69, 68, 70, 66 | 14 |

\*Word counts are approximate, computed after stripping LaTeX commands.

`manuscript/main.tex` (draft v0.3) is kept unchanged and is superseded by these three drafts.
