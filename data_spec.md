# Data Specification — Energy-Implied Prices of LLM Tokens and Crypto Tokens

**Author:** Erhan Şenlik, Hacettepe University, Chemical Engineering Department

*Draft v0.1, 2026-09-23. Implements `energy_method.md` with the author's decisions of 2026-09-23. No data has been collected yet.*

## 1. Author decisions (2026-09-23)

| ID | Decision | Value |
|---|---|---|
| D1 | Model set | The strongest frontier LLMs and the strongest Chinese LLMs |
| D2 | Crypto set | BTC, ETH, SOL, XRP |
| D4 | Electricity cost index | USA, China, Türkiye |
| D5 | Window | Last 12 months: 2025-09-23 to 2026-09-22, daily |
| D3 | Crypto energy allocation | Not specified; proposed default **per newly issued coin** for BTC, and **per unit of network energy per coin in circulation** for PoS/consensus chains (see §3.2) |
| D6 | Boundary | Not specified; proposed default **facility boundary (PUE-adjusted)** |

**Rule:** every source below must have a saved copy in `resources/` (a PDF, or a dated page snapshot) before it is used or cited.

## 2. LLM side

### 2.1 Model selection rule

Model names are not chosen by hand. The set is fixed by a reproducible rule:

- Take one public leaderboard snapshot dated 2026-09-23 and save it to `resources/`.
- Include the **top 5 non-Chinese** and the **top 5 Chinese** developers' flagship models by overall score, with one model per developer.

Candidate snapshot sources:

- [LLM Stats](https://llm-stats.com/)
- [BenchLM pricing](https://benchlm.ai/llm-pricing)
- a Chinese-model pricing overview such as [LLM Abacus](https://www.llmabacus.com/en/chinese-llm-api-pricing)

Final choice: the source with a documented method and a date stamp. For prices, the providers' own pricing pages are preferred over aggregators.

### 2.2 Series

| Series | Definition | Source | Frequency | Availability risk |
|---|---|---|---|---|
| $p_{m,\text{in}}$, $p_{m,\text{out}}$ | Listed API price, USD per 1M input/output tokens, standard tier, no batch or cache discount | Provider pricing pages; history reconstructed from dated archive snapshots and provider changelogs | Event-based (prices change rarely), expanded to daily | **Medium**: complete 12-month history may have gaps |
| CNY→USD | For Chinese providers that price in CNY | Central bank reference rate | Daily | Low |
| $e_{m,i}$ | Energy per token at facility boundary | Tier A for open-weight models; Tier B for closed models (§2.3) | Monthly | **High** for closed models (not disclosed; estimate only, with wide ranges) |

### 2.3 Energy per token for closed models (Tier B)

Closed-model developers do not disclose energy use. Their $e_{m,i}$ will therefore be a **model-based estimate**, not a measurement.

- **Hardware class.** Taken from public statements where available; otherwise the H100/H200 assumption of Oviedo et al. (2026).
- **Throughput.** Output tokens per second, taken from a public speed benchmark snapshot saved to `resources/`.
- **Node power, utilisation and PUE.** Ranges from Oviedo et al. (2026).

Chinese open-weight models (if selected) can additionally be measured directly (Tier A), which gives a cross-check on the Tier B estimates.

## 3. Crypto side

### 3.1 Series

| Series | Definition | Source (copy required) | Frequency | Availability risk |
|---|---|---|---|---|
| $P_c$ | Daily close, USD | One exchange-aggregate source (e.g., a public daily OHLC archive) | Daily | Low |
| BTC network power | Annualised electricity, TWh/yr, with lower and upper bound | Cambridge Bitcoin Electricity Consumption Index (CBECI) | Daily | Low |
| BTC issuance $N_c$ | Block subsidy × blocks per day | Blockchain data (subsidy 3.125 BTC/block since April 2024) | Daily | Low |
| ETH, SOL network power | Validator count × node power × PUE | Cambridge report comparing Ethereum and Solana energy (reported in the press; primary report to be obtained), CCRI reports | Periodic (report dates) | **Medium**: point estimates, not daily |
| XRP network power | Validator/node count × node power | XRPL or CCRI report (to be located) | Periodic | **Medium–High** |
| Supply (circulating) | Coins in circulation | Chain data / public explorer | Daily | Low |

### 3.2 Allocation (proposed default for D3)

- **BTC (proof of work).** Energy per **newly issued coin**: daily network energy divided by daily issuance. This is the mining cost of one new BTC.
- **ETH, SOL, XRP.** Issuance is not tied to energy. Energy per newly issued coin is therefore not meaningful: XRP has no issuance at all, and ETH and SOL issuance follows staking rules. The proposed default is **daily network energy per coin in circulation**, reported alongside energy per transaction as a sensitivity case.
- **Consequence.** BTC and the PoS/consensus chains are not measured on an identical basis. The paper must state this explicitly. Only BTC has an energy content per coin in the production sense.

## 4. Electricity side

| Region | Series | Source (copy required) | Frequency | Note |
|---|---|---|---|---|
| USA | Average industrial and commercial retail price, USD/kWh | U.S. EIA, Electric Power Monthly | Monthly | Daily wholesale (ISO hubs) as a sensitivity case |
| China | Industrial / large-consumer tariff, CNY/kWh (converted to USD) | NDRC and provincial grid tariff notices; China Electricity Council statistics | Monthly or by notice | **No single national daily price**; provinces hosting data centres (e.g., Inner Mongolia, Guizhou) as range |
| Türkiye | Day-ahead market clearing price (PTF), TRY/MWh; regulated industrial tariff | EPİAŞ Transparency Platform; EPDK tariff tables | Daily (PTF), quarterly (tariff) | Converted to USD at the CBRT daily rate |

## 5. Outputs (per day, per model or coin, per region)

- Energy-implied price $\pi$ (USD/kWh)
- Markup over electricity $\mu$, for each of the three regions
- Energy parity $q$ and price parity $r$
- Each output reported as median with a 5th–95th percentile band (Monte Carlo over the energy ranges)
- Time-series plots, checked visually before any statistic is reported

## 6. Order of collection (one step per turn)

1. Leaderboard snapshot, then the model list (10 models).
2. Current price pages for the 10 models, plus the 12-month price-change history.
3. Crypto daily prices (4 coins) and CBECI.
4. PoS/XRPL energy reports.
5. Electricity series (USA, China, Türkiye).
6. Energy-per-token estimates (Tier B).
7. Computation, plots and a first look.

## 7. Türkiye development cost (author decision 2026-09-23: both)

Two separate cost estimates for Türkiye:

- **(a) EACT system.** Cost of building and operating the energy-anchored token and pricing platform: software, infrastructure, the energy-index feed (oracle), and operations.
- **(b) LLM training.** Cost of training a strong language model in Türkiye: GPU capital or rental, training energy × Turkish electricity price, and data-centre overhead.

Both are to be specified (scope, definitions, sources) and approved before any calculation.

## 8. Author decision (2026-09-23): rolling flagship series

None of the selected models existed for the full window. The LLM price series is therefore a **rolling flagship series**: for each of the 10 developers and each day, the developer's top generally available model at that date and its listed price at that date are used. Model successions are marked as events. Historical flagships and prices are reconstructed from archived page copies, each saved to `resources/`.
