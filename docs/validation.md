# Validation record

Date: 10 November 2026. Author: Erhan Şenlik.

## Completed

- Offline pipeline rebuilt from archived inputs with `python3 reproduce.py --pdf`.
- Six unittest checks passed: venue accounting and break-even thresholds; AI demand/capacity and growth arithmetic; market-clearing equality and constant-index behavior; source-copy SHA-256 integrity; 365-day panel and interval ordering; consumer/producer surplus identity, distribution budget balance and relative-inequality direction.
- Exact package versions used: Python 3.11.15, NumPy 2.4.6, pandas 3.0.5, Matplotlib 3.11.2. Those package releases were checked against PyPI.
- Primary manuscript and all three inherited journal variants compiled successfully. The final logs have no undefined references or overfull boxes.
- Primary paper title/author page and results/figure page inspected at readable resolution; all pages reviewed on a layout contact sheet.
- Main paper cites thirteen archived primary sources. Fifteen downloaded sources were checked against their relevant text; unsuccessful additional downloads are marked in the manifest and are not cited in the new paper.
- Before staging, files were checked for private-key headers and common GitHub/OpenAI credential patterns; none were found. This is a bounded pattern check, not a security audit.

## Scientific limits

The new venue and macroeconomic inputs are assumptions, not fitted estimates. Tests validate arithmetic and data invariants, not those assumptions' empirical truth. No live token contract, exchange operation, hardware metering experiment or causal field test was performed. Earlier source claims were not all re-audited. The main article is complete as an analytical manuscript; author review and funding/competing-interest statements remain necessary for journal submission.

## Expanded manuscript, 10 November 2026

The main article now includes an integrated resource-cost and surplus framework, a household-incidence model, comparative statics and transition-loss examples. Scenario CSVs and LaTeX tables were regenerated, and the revised primary PDF compiled to 16 pages. The prior full pipeline validation remains applicable to unchanged historical calculations; the expansion was checked with the scenario scripts and all six tests. PDF logs contain no overfull boxes or undefined references. Local 12-word sequence comparison with archived source texts found no exact matches in the article body; this does not replace a comprehensive plagiarism service or editorial review.

## International and institutional extension, version 1.1.0

- Primary paper expanded to **25 pages**, with **24 cited references** and author Erhan Şenlik. Title: *Energy-anchored compute and tokenized resource claims: artificial intelligence, global production and shared welfare*.
- Seven World Bank indicator responses cover eight selected economies and the separate WLD aggregate for 2023. Missing values remain missing. Direct UN Comtrade HS2709 aggregates for China and the United States retain valuation and estimated-weight flags.
- New country, inventory, fuel-basket, productivity, production-cost and input-output tables were generated with `09_global_economy.py` and `08_manuscript_tables.py`. They are included in the existing offline reproduction entry point before table rendering.
- **Ten tests passed**. Four new tests cover official observation scope/missingness, stock-flow and incremental-benefit accounting, cost and network equations, and source integrity/commodity scope. The original six tests also passed.
- Revised PDF compiled without undefined citations/references or overfull boxes. All pages were reviewed on a contact sheet; the financing results and conclusion were additionally inspected at readable resolution. Bibliography sizing removed a nearly empty final page.
- All 24 citation keys resolve. Local normalized 12-word sequence comparison of the article body against archived texts in both source collections found no exact matches. This is a bounded textual check, not comprehensive plagiarism clearance.
- J.P. Morgan MMF report was verified as the copyright **2026** edition, despite 2025 underlying data. Platform volume is attributed to the provider, not treated as independently established economic surplus.
- UNCTAD's full/chapter PDF requests failed; the official report webpage was consulted through search and its official TrainForTrade summary was archived. No local full-report review is claimed.

The unchanged historical analysis was not rerun through the entire pipeline for this revision; the new dependency sequence, affected scenario scripts, all ten tests and primary-PDF build were executed. The country effects are conditional sensitivities, not causal estimates or a calibrated world general-equilibrium forecast. No live rights issuance, physical inventory audit, wage survey or institutional pilot was performed.

## Illustrated public edition, version 1.2.0

Five original explanatory figures were added to the existing profit-sensitivity figure: claim lifecycle, EACT metering and billing, country inventory-financing transmission, the illustrative input-output matrix and price response, and household incidence. They are supplied as vector PDF and PNG, with numbered captions and in-text references. The primary manuscript compiles to 29 pages without undefined references or overfull boxes. Figure generation checks the stock/flow incremental relationship, matrix solution and distribution budget against the CSV outputs. All ten unit tests pass.

Full third-party PDFs, extracted report text and webpage copies are excluded from the public branch, including its published history. A local archive and complete Git bundle preserve the private research materials before history filtering. Original URLs, reviewed-copy hashes and numerical replication inputs remain public. Tests require the numerical inputs and validate manifest metadata; they validate optional full-source copies only when present. The previously recorded private-archive checks remain historical evidence of source review.

The public branch was exported into a separate directory containing no full-source PDFs, text or webpage copies. `python3 reproduce.py --pdf` completed successfully there: all ten tests passed, all five explanatory figures regenerated, and the primary 29-page paper plus the three historical journal variants compiled. This verifies reproduction from the actual public file set, independently of optional local report copies.

## Full Turkish edition and valuation extension — 10 November 2026

- English expanded manuscript: 33 pages; Turkish full manuscript: 31 pages. Both contain seven figures and 26 cited bibliography entries. Author: Erhan Şenlik.
- Existing ten economics/data tests passed. Three publication tests passed after table generation and the figure tick-label correction: bilingual structure/equations/citations and table numeric identity; claim/fund calculations; Turkish labels surviving redraw.
- Rebuilt affected scenario calculations, bilingual figures, Turkish tables and both main PDFs. Both final LaTeX logs contain no undefined references, missing characters or overfull boxes.
- Visually inspected the Turkish full-document contact sheet, first page, new fund section, EACT billing graphic, corrected fund graphic and localized production-network figure. Extracted text confirmed that all seven Turkish figure PDFs retain Turkish labels and that the final manuscript contains no replacement characters.
- New claims are explicitly illustrative: shop USD 400,000; equipment USD 126,142.03; patent royalties USD 134,086.20. NAV accounting, creation-cost effects, annuity closed forms, valuation-error sensitivity and concentration are reproduced.
- English source figures were preserved; Turkish plots use the same data and plot objects. New references identify the SEC bulletin and historical rule guide, with original URLs and scope limits. Full third-party reports remain excluded.
- Did not rerun unchanged legacy journal builds or the previous public-export reproduction. No live market experiment, independent peer review, external plagiarism-database check or jurisdiction-specific issuance approval was performed.
