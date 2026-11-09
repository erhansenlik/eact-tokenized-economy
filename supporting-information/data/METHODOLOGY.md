# International extension: data, assumptions and attribution

Author: Erhan Şenlik. Retrieval cutoff: 10 November 2026. Observation year: 2023.

## Scope and source hierarchy

Eight purposively selected economies (TUR, USA, CHN, DEU, IND, BRA, SAU, ZAF) and the separately reported WLD aggregate are compared. This is not a representative sample or a 2026 nowcast. Country sums are never added to WLD. The raw World Bank responses report an update date of 8 October 2026. Revisions can change historical observations; the archived snapshot fixes the reproduced results.

Official statistics measure exposure. Institutional reports support mechanisms and operational descriptions. Analyst-selected parameters specify counterfactuals. None of the cited institutions estimated the tokenization effects calculated here.

| Indicator | Definition / source | Use and limitation |
|---|---|---|
| NY.GDP.MKTP.CD | GDP, current USD, World Bank WDI | Scale denominator, not a welfare measure |
| TM.VAL.MRCH.CD.WT | Merchandise imports, current USD; WTO via WDI | Annual import valuation, generally CIF; not all goods are containerized |
| TX.VAL.MRCH.CD.WT | Merchandise exports, current USD; WTO via WDI | Separate export baseline; never added to imports to compute world savings |
| TM.VAL.FUEL.ZS.UN | Fuel/import share; UN Comtrade/WITS and WB estimates | SITC section 3, broader than crude oil; classification gaps matter |
| TX.VAL.FUEL.ZS.UN | Fuel/export share; UN Comtrade/WITS and WB estimates | Same commodity scope, export basket |
| SL.GDP.PCAP.EM.KD | GDP per employed person, constant 2021 international dollars | Aggregate productivity, modeled employment; not wages or hourly output |
| NV.IND.MANF.ZS | Manufacturing value added / GDP | Context only; missing US response is not imputed |

The LPI API query returned null observations for 2023. The paper uses the actual 2023 World Bank report for its 44-day container-route measure, not an imputed country score. A route average cannot identify a country's removable documentation delay.

UN Comtrade requests use annual goods, HS2709, 2023, China (156) and United States (842), flows M and X, world partner 0, second partner 0, customs C00 and transport mode 0. Each used response contains exactly two records. Returned HS classification is H6, world-partner values are aggregates (`isReported=false`, `isAggregate=true`), and Chinese import weight is estimated. Primary import values are CIF and exports FOB. No density conversion to barrels or spot-price inference is made. Türkiye's empty HS2709 response is retained as missing, not zero. Its published fuel share is not asserted to cover its full energy-import bill.

Unsuccessful downloads and invalid initial indicator requests remain explicitly marked in `resources/global_economy_2026-11-10/sources.json`. Correct merchandise indicator identifiers include `.WT`. HTTP errors and empty observations are not used as numerical zeros.

## Calculated scenarios

- **Inventory:** `K = M * 0.25 * 2 / 365`; annual financing equivalent `S = K * 0.08`. A second column attributes only 25% of S to tokenization beyond a conventional digital comparator. All rates are assumptions. Capital stock release is not annual income. Operating and implementation costs are excluded from the gross table.
- **Break-even:** annual cost `kappa * M`, with assumed `kappa=0.0005`, requires `days = 365*kappa/(eta*adoption*rate)`. This equals 9.125 days for eta=1 and 36.5 for eta=0.25. The cost denominator is the entire import baseline, not just covered transactions.
- **Fuel baskets:** with 20% uniform fuel price change, import price changes by `0.2 * fuel import share`, holding other prices and all quantities fixed. Terms of trade use the ratio of export and import price indices. This is not CPI. No world terms-of-trade result is interpreted.
- **Crude oil:** a 20% change in recorded primary values at fixed quantity. Because import values include freight and insurance, this is a landed-value sensitivity, not a pure spot crude price shock. Crude and broader fuel results overlap and must not be summed.
- **Labour productivity:** multiply official PPP output per employed person by 3%, under fixed employment, hours, composition and prices. The 3% is an assumption. Results are international-dollar output equivalents, not wages and not additive to current-USD financing results. A 3% productivity increase at fixed wage lowers unit labour cost by 2.91%; 5% wage growth instead raises it by 1.94%.
- **Production basket:** labour .30, materials .30, energy .15, logistics .10, capital services .10, administration .05. Eligible reductions are respectively .15, 0, 0, .10, .05, .20, multiplied by adoption. Subtract implementation .004. Central adoption .50 yields net saving .031 and price reduction .0186 at pass-through .60. These are not estimated national coefficients.
- **Stress:** add .15 times the energy-price shock and .40 times depreciation to costs. Fixed-share first-order approximation omits interaction terms, including depreciation on fuel whose foreign-currency price has also risen.
- **Network:** supplied 3x3 input-output matrix is assumed. Rows are supplying sectors; columns use inputs. Solve `(I-A.T) dp = dv`; tests check the residual, a zero-network case and rejection of a nonproductive unit matrix. No calibrated global multiplier is claimed.
- **Physical rights:** real-estate capitalization, road capacity/fees and unit labour cost examples are assumptions. Road fees are gross before displaced toll revenue and all costs. Neither a property value increase nor token issuance creates additional housing or oil.

## Institutional evidence and exact editions

- World Bank, *Connecting to Compete 2023*, executive summary: physical trade timing. Reviewed PDF checksum and source URL retained; full text is not redistributed.
- United Nations, *Handbook on Supply, Use and Input-Output Tables with Extensions and Applications* (2018), chapter 20: accounting and price-model framework. Reviewed PDF checksum and source URL retained; the paper's matrix is not copied or calibrated from it.
- UNCITRAL MLETR (2017), explanatory webpage: control, integrity, identification and electronic transferable records. Not automatic legal authority to tokenize a road or land title.
- UNCTAD *Review of Maritime Transport 2025*: official report page consulted and official TrainForTrade summary archived. Full/chapter PDF requests returned 403; no claim is made that those PDFs were locally reviewed. Used to support bounded statements about disruption and volatile maritime costs.
- J.P. Morgan *Project EPIC* (2024): privacy, identity and composability requirements. Provider report, not independent impact evaluation.
- J.P. Morgan Asset Management, *Tokenization of Money Market Funds*: archived **copyright 2026** edition, although several underlying market data dates are in 2025. Pages 7–11 discuss capabilities and conditions. The possible 60–90 minute improvement is configuration-dependent and is not used to calibrate physical cargo savings.
- Kinexys webpage retrieved 10 November 2026: reports >USD 3tn cumulative and >USD 7bn average daily volume, footnoted as JPMC proprietary 2025 data. These are reported processed values, not AUM, revenues, GDP or independently measured surplus. Different report scopes are not spliced into a growth series.

The near-term horizon 2027–2030 is an analytical scenario horizon, not an institutional adoption forecast. Institutional brand names do not establish the causal validity of the proposed mechanism.
