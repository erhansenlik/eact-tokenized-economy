# Evidence ledger

Author: Erhan Şenlik. Evidence cutoff: 10 November 2026.

This targeted source review supports the integrated paper. It does not replace a systematic literature search. Full source copies and extracted text are stored under `resources/market_structure_2026-11-10/`; `sources.json` records addresses, dates, checksums and failed download attempts. Only successfully archived sources are cited in the new paper.

| Claim | Evidence type | Source and locator | Boundary |
|---|---|---|---|
| DTC launched its tokenization service on 28 October 2026 | Institution's launch announcement | `dtcc2026.html`, launch and entitlement paragraphs | Does not prove universal eligibility, liquidity or revenue gains |
| Nasdaq schedules 23/5 for 6 December 2026 | Institution's announced schedule | `nasdaq2026.html`, current hours and future hours sections | Future at cutoff; not a completed rollout; not 24/7 |
| Clearing fund 12.8 to 9.8 billion USD | Reported before/after observation | `dtcc2024.pdf`, Clearing Fund section | Three-month comparison; the previous-month comparison is 12.2 to 9.8; no tokenization attribution |
| Atomic settlement can increase funding needs relative to netting | Institutional analysis | `bis2024.pdf`, clearing and settlement discussion | Depends on settlement design, not a universal funding increase |
| Tokenization introduces liquidity and operational vulnerabilities | Institutional analysis | `fsb2024.pdf`, executive summary and section 3 | Report dated 2024; not a 2026 market-size observation |
| Extended trading can have lower liquidity and wider spreads | Regulatory risk disclosure | `finra2014.pdf`, attachment A | Directional risk, not a measured effect size |
| Customer-support productivity increased 14% | Original empirical working paper | `brynjolfsson2025.pdf`, abstract (archived **2023** NBER version) | 5,179 agents; issues resolved/hour; not an aggregate GDP effect. Filename retained from acquisition; bibliography cites 2023 |
| 0.66% TFP over ten years | Conditional macroeconomic estimate | `acemoglu2024.pdf`, abstract and introduction | Not an annual gain or a limit on every future AI channel |
| Benchmark inference price 20 to 0.07 USD/million tokens | Published historical benchmark comparison | `stanford2025.pdf`, Research and Development, inference costs | November 2022 to October 2024; different models at a benchmark threshold; no forward extrapolation |
| 485 TWh in 2025; approximately 950 in 2030 | Estimated history plus scenario | `iea2026.pdf`, executive summary and demand outlook | All data centres; 2030 is projected, not observed |

## Scenario inputs

All venue inputs in `table_market_scenarios.csv` are assumptions. The baseline is annual volume USD 1 trillion, net fee 1 bp, variable cost 0.2 bp and fixed cost USD 20 million. Additional custody/service revenue is 0.5 bp on genuinely additional accessible assets. Rewrapped incumbent assets are excluded from incremental assets to prevent double counting. Profit is operating profit before financing and tax.

The 32.5% profit-preservation threshold is conditional on central-case fee, cost and new-asset turnover. The threshold for revenue alone is 11.875%. The sensitivity figure varies incumbent-volume response and fees, not probabilities.

The AI demand experiment assumes a 30% constant-quality price reduction, elasticities 0.5, 1, 1.5 and 2, and either unconstrained capacity or a 1.2× cap. It is not calibrated from historical token-price changes. Energy rebound uses a separate assumed 30% energy-intensity reduction.

The growth experiment uses `s × adoption × cost saving − implementation burden`. Inputs are explicitly listed in `table_ai_growth.csv`. It is a first-order resource accounting exercise and excludes general-equilibrium responses. Ten-year annualization does not imply permanent trend growth.

## Earlier dataset limitations

The historical panel spans 23 September 2025 through 22 September 2026. Model selection applies the later Arena ranking retrospectively; it is not a contemporaneous selection strategy. Energy intensity is a common distribution, not model-specific measurement. BTC network power is interpolated after 22 March 2026. Some electricity observations are carried forward. PoS allocation is annual per circulating coin; BTC allocation is per newly issued coin. These quantities must not be described as identical embodied-energy measures.

The new integrated paper does not use this inherited panel to establish a causal return to tokenization or to estimate the new demand elasticities. Original literature claims and journal metrics in historical notes have not all been independently re-audited.
