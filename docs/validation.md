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
