# EACT: AI, tokenized resource claims and the global economy

**Author: Erhan Şenlik**

Research on energy-denominated AI compute, continuous trading, asset tokenization and their effects on competition, pricing, revenue, economic growth and household welfare. The package contains a complete analytical manuscript, reproducible scenario calculations and an earlier energy-pricing study.

## Read the paper

The bilingual illustrated edition includes seven figures: fund formation and arbitrage, the profit-sensitivity plot, and claim lifecycle, EACT billing, inventory financing, input-output transmission and household incidence. Vector PDF and high-resolution PNG versions are in `manuscript/figures/`.

- [Türkçe tam makale (PDF)](manuscript/tokenized_economy_tr/main.pdf): akademik metnin tamamı; Türkçe şekiller ve tablolar, aynı denklemler ve kaynakça. [Türkçe LaTeX kaynağı](manuscript/tokenized_economy_tr/main.tex).
- [Main paper (PDF)](manuscript/tokenized_economy/main.pdf): *Energy-anchored compute and tokenized resource claims: artificial intelligence, global production and shared welfare*.
- [Editable LaTeX](manuscript/tokenized_economy/main.tex) and [references](manuscript/tokenized_economy/references.bib).
- [Evidence ledger](docs/evidence_ledger.md): observations, assumptions, source locations and limits.
- [Turkish summary](docs/ozet_tr.md).
- [International data and model methodology](docs/global_method.md): World Bank, UN and J.P. Morgan sources, definitions, assumptions and limitations.

Evidence cutoff: **10 November 2026**. Numerical market and growth scenarios are conditional calculations, not forecasts or measured causal effects. The paper distinguishes a token's price, provider revenue, operating profit and economy-wide value added.

## Main findings from the scenarios

| Quantity | Result | Interpretation |
|---|---:|---|
| Weekly availability, 24/7 versus 6.5/5 | 5.17× | Hours, not predicted volume |
| Weekly availability, 24/7 versus 16/5 | 2.10× | Includes the existing extended-session alternative |
| Central venue revenue change | +10.5% | Assumes +35% total volume and a fee reduction |
| Central venue operating-profit change | −7.5% | Includes additional annual operating costs |
| Existing-volume uplift preserving baseline profit | 32.5% | Also requires USD 100 billion new-asset turnover |
| AI revenue after a 30% price cut, elasticity 1.5 | +19.5% | Unconstrained capacity |
| Same AI price cut with capacity capped at 1.2× | −16% | Supply limits the demand response |
| Central task-cost scenario | +1.2% output level | Approximately 0.119% annual equivalent over ten years |

The expanded paper derives producer and consumer surplus from a common demand-and-cost model, then uses a separate household-incidence model to distinguish aggregate gains from broad welfare improvements. In the two illustrative distribution cases, the bottom income quintile receives 13% or 2.5% of the same total surplus. These are assumed scenarios, not country estimates.

The international extension distinguishes property ownership, rental income, petroleum delivery and time-specific route capacity. It uses World Bank and UN observations for eight economies plus the world aggregate, and evaluates institutional evidence from J.P. Morgan alongside BIS/FSB reports. Under explicit assumptions, world inventory-financing benefits are USD 2.67bn annually before costs, or USD 0.67bn if only one quarter is additional to ordinary digitalization. These are conditional financing equivalents, not GDP forecasts.

The valuation extension examines a shop ownership/rent claim, equipment leasing and patent royalties. It derives discounted cash-flow values, an audit-information sensitivity, pooled NAV, creation/redemption costs, diversification and beneficial-owner concentration. Tokenization can make an owner’s valuation contestable; it does not eliminate prices, monopolies or underlying liquidity constraints. A tokenized asset is not automatically an ETF. All new numerical cases are explicitly hypothetical.

## Reproduce

Python 3.11 or later. The exact installed package versions used for the local run are recorded in `requirements.txt`.

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python reproduce.py
python -m unittest discover -s tests -v
```

Inputs are archived locally; analysis does not require network access. `reproduce.py` runs the scripts in dependency order, regenerates tables and figures, then runs checks. It rewrites generated outputs under `data/` and `manuscript/`.

To compile both language editions and three inherited journal variants, install TeX Live with `latexmk`, `elsarticle`, `natbib`, `url`, `xurl`, Turkish Babel support (`babel-turkish` / `texlive-lang-european`) and the packages declared in the manuscript preambles, then run:

```sh
python reproduce.py --pdf
```

For all expanded scenarios alone:

```sh
python code/07_market_economics.py
python code/09_global_economy.py
python code/08_manuscript_tables.py
```

## Project layout

- `code/01` to `06`: archived rolling model prices, energy-price panel, figures, summary statistics, training-cost benchmark and pricing simulation.
- `code/07_market_economics.py`: venue accounts, sensitivity figure, AI demand/capacity and task-cost growth scenarios.
- `code/10_explanatory_figures.py`: reproducible process diagrams and data-linked explanatory figures.
- `code/09_global_economy.py`: official 2023 country baselines, inventory financing, fuel-price exposure, productivity sensitivity and an illustrative input-output price model.
- `code/08_manuscript_tables.py`: tables generated from CSV results, including corrected legacy simulation results.
- `data/`: derived results and the historical CBECI input.
- `manuscript/tokenized_economy/`: primary integrated paper.
- `manuscript/applied_energy/`, `tfsc/`, `fgcs/`: earlier energy-study journal drafts, rebuilt with calculation corrections. Their editorial placeholders remain visible; they are not submission-ready substitutes for the main paper.
- `manuscript/main.tex`, `Claude outputs/`: historical drafts retained for provenance.
- `resources/market_structure_2026-11-10/`: source URLs and SHA-256 manifest for the expansion; full reports retained only in the local archive.
- `resources/snapshots/`: earlier price, energy and model snapshots.
- `tests/`: calculation invariants, clearing equality, data integrity and source-copy checks.

## Scope and source rights

The project does not issue tokens, operate an exchange, trade assets or deploy a billing service. An EACT is a proposed service contract, not a claim that energy determines every asset's fair value. Universal tokenization is treated as a design ambition subject to the rights and obligations of each asset.

Third-party sources retain their original terms. Full report and webpage copies are excluded from this public distribution. Public availability does not assert a blanket open-source or document licence.

The main text and calculations are complete as an analytical research manuscript. Journal submission still requires the author's final review and funding/competing-interest declarations. There is no journal acceptance, independent peer review, live EACT pilot or causal validation of the scenario assumptions.

## Public source distribution

Full third-party report PDFs, extracted report text and webpage copies are excluded from the public repository and its published branch history. The reviewed private archive is retained locally. Citations, original URLs, source checksums and numerical replication inputs remain available. No blanket license is asserted over third-party material. Source tests validate manifest structure and check full-copy hashes when those optional local files exist; all numerical inputs required by the calculations are still required. Historical validation records describe the earlier private archive and are superseded by this publication note for distribution scope.
