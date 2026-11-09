# Literature Review — Energy-Anchored Compute Token (EACT)

**Author:** Erhan Şenlik, Hacettepe University, Chemical Engineering Department

*Version 2.0, 2026-09-23. Window: 2022–2026 (last four years). This version supersedes `literature_review_round1.md` (2021–2026, single query), which is kept unchanged for the record.*

## 1. Method

**Sources.** Scopus, via Hacettepe University institutional access, is the primary index. Web of Science Core Collection was used for the primary query only (round 1). Abstracts were retrieved by DOI from OpenAlex, an open scholarly metadata index. Preprints were located by web search on arXiv. No bulk export was made; records were read one query at a time.

**Queries.** All Scopus queries use `TITLE-ABS-KEY(...) AND PUBYEAR > 2021`, and results are sorted by citation count. The full strings are in Appendix A.

| ID | Strand | Records (Scopus, 2022–2026) | Screened |
|---|---|---|---|
| Q1 | Blockchain/tokenized pricing of AI and cloud compute | 83 | all (title) |
| Q2b | Energy-backed tokens and energy units of account | 192 | top 35 |
| Q3 | Pricing of LLM / generative-AI services | 63 | all |
| Q4 | Energy consumption of LLM inference | 606 | top 40 |
| Q5 | DePIN and decentralized compute markets | 119 | top 60 |
| Q6 | Utility-token pricing and tokenomics | 35 | all |
| Q7 | Cloud/GPU spot, futures and commodity pricing | 59 | all |
| Q8 | Stablecoin peg and stability mechanisms | 121 | top 40 |
| Q9 | Energy-aware pricing of data-center computing | 15 | all |
| Q10 | Computing–electricity joint markets | 20 | all |
| Q11 | Energy per token / per query of LLMs | 62 | top 35 |
| Q12 | Proof of useful work / proof of learning | 106 | top 35 |
| — | arXiv (web search, 5 searches) | — | 6 preprints |

Q2 (196 records) was replaced by Q2b because biology papers on ATP as the "energy currency" of the cell dominated its results. Q5 contains noise from physics ("depinning") and from NLP ("token compression"); these records were excluded at screening.

**Screening.** About 700 titles were screened. A core set of 50 records was selected and their abstracts were read; 45 abstracts were available. Six arXiv preprints were added. Each record is scored for **similarity to the EACT claim**:

- 0: unrelated
- 1: adjacent
- 2: shares one of the two pillars
- 3: same claim

The two pillars are (i) a tokenized or standardized unit for AI compute and (ii) energy as the anchor of that unit's value.

## 2. Thematic synthesis

### 2.1 Pricing of LLM and generative-AI services (Q3)

Research on LLM pricing is recent (mostly 2025–2026) and lies almost entirely in the fiat, per-token paradigm:

- **Value-based pricing.** Patias et al. (2026) parametrise price by input complexity, model usage and output.
- **Tiered token pricing.** Peng et al. (2026) derive tiered token prices under user heterogeneity for on-premises LLMs.
- **Game-theoretic pricing.** Su et al. (2026) model QoS-aware Stackelberg pricing for Large-Model-as-a-Service. Li et al. (2026, *IEEE TMC*) develop dynamic pricing of edge DNN inference.
- **Cost reduction on the user side.** FrugalGPT (Chen et al., 2024, *TMLR*) cascades models to reduce API cost.

The closest peer-reviewed work is **Liu et al. (2026, ACM Sustainability Week Companion)**. It formulates a *network-constrained token-flow market* in which dual variables yield *locational marginal prices* for AI workloads. Data movement is priced in physical units. The approach transfers electricity-market (LMP) logic to generative-AI dispatch. Prices remain monetary, however, and the unit of account is not energy.

### 2.2 Tokenized and decentralized compute markets (Q1, Q5, Q12)

A mature body of work prices compute on blockchains with auctions, Stackelberg games and contract theory:

- Fan et al. (2021, *IEEE TCSS*; outside the window, cited as foundational) price cloud/edge computing resources for mobile blockchain.
- Qiu et al. (2022, *IEEE TCCN*) survey auction and mechanism design in edge computing.
- AI-Bazaar (Ren et al., 2023, *IEEE TCC*) builds a cloud-edge computing-power trading framework for AI services.
- Other work covers combinatorial double auctions for cloud markets (*FGCS* 2022; *IEEE IoTJ* 2025).

Tokenized compute markets for LLMs appear from 2025:

- PolyLink (2025) decentralizes LLM inference on a blockchain.
- Gergov et al. (2026, *Mathematics*) benchmark agents negotiating GPU resources in a *token-denominated double auction*.
- Dushin (2026) models a decentralized AI-inference market.

The DePIN literature develops the incentive layer: a taxonomy (Ballandies et al., 2023), challenges (Lin et al., 2025, *IEEE Network*), tokenomics (Alshater et al., 2026) and optimal coverage (Ruiz-Ogarrio, 2026, *FRL*).

Proof-of-useful-work and proof-of-learning (Fitzi et al., 2022, Ofelimos; Fang et al., 2023) tie token issuance to useful computation. Their security remains contested (Fang et al., 2023, "more broken than you think").

**Gap relative to EACT.** In all these works the token is either a native crypto asset with a market-determined price or a fiat-denominated credit. None defines a physically anchored unit.

### 2.3 Energy per token as a measurable quantity (Q4, Q11, arXiv)

This strand supplies the **measurement foundation** for EACT's parameter $e_{m,i}$:

- **Metric proposals.** Wilhelm et al. (2025, EuroMLSys) argue for energy per token as the primary inference metric. Liu X. et al. (2026, arXiv position paper) formalise a *Token Production Function* bounded by energy-per-token ceilings. They ask papers to report J/token and PUE-adjusted delivered power, and they note that listed API prices vary by more than an order of magnitude across providers.
- **Measurement tools and benchmarks.** TokenPowerBench (Niu et al., 2026, AAAI) and fine-grained energy accounting in production serving (Yuan et al., 2026) provide instrumentation.
- **Calibration values.** Oviedo et al. (2026, *Joule*) estimate a median of **0.31 Wh/query** (IQR 0.16–0.60) for frontier models on H100 nodes, rising to 3.91 Wh for long test-time-scaling queries.
- **Energy structure per request.** Vellaisamy et al. (2026, arXiv) decompose energy into a fixed prefill cost and a marginal per-token cost (e.g., 7.46 → 0.72 J/token as output grows from 10 to 512 tokens). They explicitly report a *mismatch between token-based pricing and actual GPU energy*.
- **Earlier measurement studies.** Fernandez et al. (2025, ACL), Argerich & Patiño-Martínez (2024, *IEEE Access*), Patel et al. (2024, ASPLOS) on power management, and LLMCarbon (Faiz et al., 2024, ICLR).

**Implication for EACT.** Energy per token is now measurable, benchmarked and published with uncertainty ranges. This supports the feasibility of an energy-anchored unit. The prefill/decode decomposition also argues for separate $e_{m,\text{in}}$ and $e_{m,\text{out}}$ terms, which EACT already has.

### 2.4 Energy-aware pricing and computing–electricity coupling (Q9, Q10)

Power-systems research is beginning to couple computing and electricity markets:

- Deng et al. (2026, *IEEE Trans. Smart Grid*) develop a market-driven joint trading strategy for computing services and electricity.
- Xie et al. (2026, *IEEE TCCN*) propose carbon-tracking resource trading in green computing power networks.
- Two Chinese-language studies address computing-power–electricity coordination and joint planning (2024–2026).
- Energy-aware computing pricing for data centers: Sun et al. (2025, IEEE PES GM); Guan et al. (2025) with spatio-temporal electricity cost.
- Energy-based cost models for containers: Moreira et al. (2022).
- Demand-flexibility work reshapes LLM power profiles (Wang et al., 2025, *Advances in Applied Energy*).

**Gap relative to EACT.** Here energy enters as a *cost input* or a *coupled market*. It is never the *unit of account* in which compute claims are denominated.

### 2.5 Energy-backed tokens (Q2b)

Energy-backed tokens exist in peer-to-peer electricity trading:

- Mehdinejad et al. (2022, *Energy*) and Alsenani (2023, *IJEPES*) study energy-backed token trading among prosumers and electric vehicles.
- Marin et al. (2023) use multi-token standards for building flexibility.
- Energy tokens have also been studied as a financial asset class (connectedness studies, 2024).

In these works the token represents **delivered electricity**. It does not represent **computation priced in energy**. Grey literature also reports *GPU-backed stablecoins* (e.g., USD.AI, 2025, reported by CoinDesk). These use GPUs as loan collateral for a dollar-pegged coin, which is a different construct from an energy-denominated compute unit.

### 2.6 Token-economic and monetary foundations (Q6, Q8, Q7)

High-impact finance and economics journals supply the theory EACT must engage with:

- **Utility-token valuation.** Prat, Danos & Marcassa (2025, *Management Science*) derive fundamental utility-token prices with endogenous velocity. Shakhnov & Zaccaria (2023, *Management Science*) analyse utility tokens and pricing power. Chod et al. (2023, *JFE*) study product-market competition with crypto tokens.
- **Token monetary policy.** Jermann (2025, *J. Monetary Economics*) derives optimal token monetary and fee policies. Cong et al. (2025, *JCF*) set out the economics of oracles, which matter for any energy-price index feed.
- **Stablecoin stability.** Catalini et al. (2022, *ARFE*); Lyons & Viswanath-Natraj (2023, *JIMF*) on arbitrage; Klages-Mundt & Minca (2022, *Mathematical Finance*) on deleveraging; Gorton et al. (2025, *JFQA*) on leverage and pegs; Hui et al. (2025, *JIMF*) on peg-stabilising mechanisms.
- **Compute as a commodity.** Dierks & Seuken (2022, *Management Science*) show that cloud spot markets can cannibalise fixed-price revenue, and Dierks et al. (2024) ask when prices should stay fixed. Both results are directly relevant to regimes R1 and R2. Liwang et al. (2022, *IEEE TSC*) propose futures-based resource trading.
- **Token futures (preprint).** **Xing (2026, arXiv)** proposes a *Standard Inference Token (SIT)* and standardized token futures contracts, drawing explicit analogies to electricity futures. Simulation shows a 62–78% reduction in enterprise compute-cost volatility.

## 3. Closest competitors and positioning

| Work | Standardized compute unit | Energy anchor | Market mechanism | Simulation |
|---|---|---|---|---|
| Xing 2026 (arXiv) — SIT futures | **Yes** (SIT) | No (analogy to electricity only) | Futures exchange | Yes (jump-diffusion MC) |
| Liu et al. 2026 (ACM) — token-flow LMP | Token-equivalent workload | No (physical units only for data transfer) | LP market clearing, locational prices | Yes (5- and 20-node) |
| Gergov et al. 2026 (*Mathematics*) | Token-denominated resources | No | Double auction, MARL | Yes |
| Liu X. et al. 2026 (arXiv position) | Token Production Function | Energy as a *constraint*, not a unit | None | No |
| Mehdinejad 2022 / Alsenani 2023 | Energy-backed token | Yes, but the token is electricity itself | P2P energy trading | Yes |
| **EACT (this work)** | **Yes** (claim on $E_0$ Wh) | **Yes (unit of account)** | R1/R2/R5 + energy-indexed reference | Yes (planned) |

**Provisional gap statement.** Across the reviewed 2022–2026 literature, no work was found that denominates LLM/AI compute claims in energy units. In EACT, a unit of energy is the unit of account, and the fiat price is derived from an energy-cost index with parameters that are revised periodically. The closest works either standardise the token without an energy anchor (Xing 2026) or price AI services with electricity-market methods in money (Liu et al. 2026).

*This statement is provisional* for the reasons given in §5.

## 4. Venue map (where related work is published)

This map shows only where related work has appeared. It is not the Phase 2 target-journal selection, because impact metrics were not checked.

- **Economics/finance/management:** *Management Science* (Dierks & Seuken 2022; Shakhnov & Zaccaria 2023; Prat et al. 2025), *J. Financial Economics*, *J. Monetary Economics*, *J. Int. Money and Finance*, *Mathematical Finance*, *Finance Research Letters*, *Annual Review of Financial Economics*.
- **Information systems / operations:** *Decision Support Systems*, *European J. Operational Research*, *Int. J. Production Economics*, *Information Processing & Management*.
- **Computing/services:** *IEEE Trans. Services Computing*, *IEEE Trans. Cloud Computing*, *IEEE Trans. Mobile Computing*, *IEEE Internet of Things J.*, *Future Generation Computer Systems*.
- **Energy:** *Joule*, *Applied Energy*, *Advances in Applied Energy*, *Energy*, *IEEE Trans. Smart Grid*.
- **Blockchain-specific:** *Frontiers in Blockchain*, IEEE ICBC.

## 5. Conditions, result, untested

- **Conditions:** Scopus 2022–2026 with 12 queries; WoS for the primary query only; title screening of about 700 records; abstracts for 45 core records; arXiv via web search; one screener (Claude); English only.
- **Result:** No same-claim record (similarity 3) was found. Similarity-2 works are listed in §3. The closest is Xing (2026), which shares the standardized-unit pillar but not the energy anchor.
- **Not tested:**
  - Full texts. Only abstracts were read, and 5 core records lack abstracts: *IEEE TSC* 2026, ICSA-C 2026, MeditCom 2026, Mehdinejad 2022, Alsenani 2023.
  - WoS for Q2b–Q12. IEEE Xplore and ScienceDirect were not queried directly.
  - SSRN (economics working papers).
  - Chinese-language records (2 identified, not read).
  - Records below the screening cut-off in Q2b, Q4, Q5, Q8 and Q12.
  - Patents and industry white papers.
  - Journal quartiles and impact factors (Phase 2).

The novelty claim should be re-checked against these before submission.

## 6. Downloaded full texts (`resources/`)

Thirteen open-access PDFs were downloaded, and the first page of each was checked against the title:

| File | Record |
|---|---|
| Xing2026_AITokenFutures_SIT_arXiv.pdf | Closest competitor |
| LiuX2026_EnergyToTokenProduction_arXiv.pdf | Energy-to-token production (position) |
| Vellaisamy2026_RequestTokenEnergyCosts_arXiv.pdf | Prefill/decode energy decomposition |
| Oviedo2026_EnergyUseAIInference_Joule_arXiv.pdf | Wh/query calibration (arXiv version of the *Joule* article) |
| Wilhelm2025_EnergyPerToken_EuroMLSys_arXiv.pdf | Energy-per-token metric (arXiv version) |
| Niu2026_TokenPowerBench_AAAI.pdf | Power benchmark |
| Fernandez2025_EnergyConsiderationsLLMInference_ACL.pdf | Inference energy |
| Argerich2024_EnergyEfficiencyLLMInference_IEEEAccess.pdf | Inference energy (repository copy) |
| Li2026_DynamicPricingDNNInference_TMC_arXiv.pdf | Edge-AI inference pricing |
| Alshater2026_DePINTokenomics_FrontBlockchain.pdf | DePIN tokenomics review |
| Sadykhov2023_DeTEcT_TokenPricing_FrontBlockchain.pdf | Token-economy pricing |
| KlagesMundt2022_NoncustodialStablecoins_MathFinance_arXiv.pdf | Stablecoin stability model |
| Lyons2023_WhatKeepsStablecoinsStable_JIMF_Warwick.pdf | Stablecoin arbitrage (repository copy) |

**Not downloaded.** The following open-access items are served behind bot checks, and those checks were not bypassed. They need manual download through a normal browser session, or through the library for paywalled items:

- ACM: Liu et al. 2026 (**priority**, closest peer-reviewed competitor), Patias 2026, Peng 2026, Yuan 2026, Patel 2024
- MDPI: Gergov 2026
- HAL: Prat et al. 2025
- Annual Reviews: Catalini et al. 2022
- Elsevier: Jermann 2025, Wang 2025, Ruiz-Ogarrio 2026

Paywalled priority items: Deng et al. 2026 (*IEEE TSG*), Dierks & Seuken 2022 (*MS*), Shakhnov & Zaccaria 2023 (*MS*), AI-Bazaar 2023 (*IEEE TCC*), Sun et al. 2025 (IEEE PES GM).

## Appendix A — Scopus query strings

Every query ends with `AND PUBYEAR > 2021`.

- **Q1** `TITLE-ABS-KEY( ( "large language model*" OR llm OR "AI inference" OR "GPU comput*" OR "cloud comput*" OR "compute market*" ) AND ( pricing OR "price mechanism" OR auction OR "market design" OR "unit of account" ) AND ( tokeni?ation OR "crypto* token" OR blockchain OR "energy-backed" OR "energy-denominated" OR "energy-based pricing" ) )`
- **Q2b** `TITLE-ABS-KEY( ( "energy-backed" OR "energy-based currency" OR "energy currency" OR "energy standard" OR "energy-denominated" OR "energy money" OR kwh OR "kilowatt-hour" OR "energy token*" ) AND ( cryptocurrenc* OR blockchain OR stablecoin* OR "unit of account" OR monetary ) )`
- **Q3** `TITLE-ABS-KEY( ( "large language model*" OR "generative AI" OR "LLM API*" OR "AI service*" ) AND ( pricing OR "price discrimination" OR "pricing strateg*" OR "usage-based pricing" OR "pay-per-use" ) AND ( token* OR inference OR API* ) )`
- **Q4** `TITLE-ABS-KEY( ( "large language model*" OR llm* ) AND inference AND ( "energy consumption" OR "energy efficiency" OR "energy per token" OR "carbon footprint" OR "power consumption" ) )`
- **Q5** `TITLE-ABS-KEY( "decentralized physical infrastructure" OR depin OR "decentralized compute market*" OR "decentralized computing market*" OR "GPU marketplace*" OR "compute token*" OR "computing power trading" OR "computing power market*" OR "compute credit*" )`
- **Q6** `TITLE-ABS-KEY( ( "utility token*" OR tokenomics OR "token economics" OR "token economy" ) AND ( pricing OR valuation OR "price stability" OR "monetary policy" ) )`
- **Q7** `TITLE-ABS-KEY( ( "cloud computing" OR gpu* OR "computing resource*" OR "compute capacity" ) AND ( commodit* OR "futures market*" OR "spot market*" OR "forward contract*" OR "spot price*" ) AND pric* )`
- **Q8** `TITLE-ABS-KEY( stablecoin* AND ( peg OR "price stability" OR "stability mechanism" OR "collateral*" ) )`
- **Q9** `TITLE-ABS-KEY( ( "data center*" OR datacenter* OR cloud ) AND ( "energy-aware pricing" OR "energy-based pricing" OR "electricity cost*" OR "energy cost*" ) AND ( "pricing model*" OR "pricing scheme*" OR "pricing mechanism*" ) )`
- **Q10** `TITLE-ABS-KEY( ( "computing power" OR "computing-power" OR compute OR "data center*" ) AND ( "computing-electricity" OR "computing-power-electricity" OR "compute-energy" OR "energy-computing" OR "computing and electricity" OR "computing power and electricity" OR "computing-energy" ) AND ( pricing OR market* OR trading ) )`
- **Q11** `TITLE-ABS-KEY( ( "large language model*" OR llm* OR "generative AI" ) AND ( "per token" OR "per query" OR "per request" OR "per prompt" OR joule* ) AND energy )`
- **Q12** `TITLE-ABS-KEY( "proof of useful work" OR "useful proof of work" OR "proof-of-useful-work" OR "proof of learning" OR "proof-of-learning" OR "proof of training" OR "proof of inference" )`

## Appendix B — Core record identifiers (DOI)

| Short ref | DOI |
|---|---|
| Liu et al. 2026, token-flow locational pricing | 10.1145/3765611.3815064 |
| Patias et al. 2026, value-based LLM pricing | 10.1145/3803291.3803360 |
| Peng et al. 2026, differentiated token pricing | 10.1145/3773656.3773662 |
| Li et al. 2026, edge-AI dynamic pricing (*IEEE TMC*) | 10.1109/TMC.2025.3647531 |
| Gergov et al. 2026 (*Mathematics*) | 10.3390/math14111828 |
| PolyLink 2025 | 10.1109/Blockchain67634.2025.00023 |
| Budget-aware edge AI inference auctions (*IEEE TSC* 2026) | 10.1109/TSC.2026.3711102 |
| AI-Bazaar 2023 (*IEEE TCC*) | 10.1109/TCC.2022.3201544 |
| Dushin 2026, decentralized AI inference market | 10.1109/Inforino68543.2026.11556827 |
| Wilhelm et al. 2025, energy per token | 10.1145/3721146.3721953 |
| Niu et al. 2026, TokenPowerBench | 10.1609/aaai.v40i38.40535 |
| Oviedo et al. 2026 (*Joule*) | 10.1016/j.joule.2026.102430 |
| Yuan et al. 2026, energy accounting | 10.1145/3820441.3820447 |
| Francois et al. 2026, One-Token Model | 10.1109/ICSA-C68850.2026.00062 |
| Fernandez et al. 2025 (ACL) | 10.18653/v1/2025.acl-long.1563 |
| Argerich & Patiño-Martínez 2024 (*IEEE Access*) | 10.1109/ACCESS.2024.3409745 |
| Patel et al. 2024 (ASPLOS) | 10.1145/3620666.3651329 |
| Wang et al. 2025 (*Adv. Applied Energy*) | 10.1016/j.adapen.2025.100232 |
| Deng et al. 2026 (*IEEE TSG*) | 10.1109/TSG.2026.3674957 |
| Xie et al. 2026 (*IEEE TCCN*) | 10.1109/TCCN.2026.3728033 |
| Sun et al. 2025, energy-aware computing pricing | 10.1109/PESGM52009.2025.11225529 |
| Guan et al. 2025, energy-aware cloud pricing | 10.1109/PSET66242.2025.11296454 |
| Moreira et al. 2022 (*IJGUC*) | 10.1504/IJGUC.2022.10053313 |
| Mehdinejad et al. 2022 (*Energy*) | 10.1016/j.energy.2021.122713 |
| Alsenani 2023 (*IJEPES*) | 10.1016/j.ijepes.2023.109005 |
| Shakhnov & Zaccaria 2023 (*MS*) | 10.1287/mnsc.2023.4917 |
| Prat, Danos & Marcassa 2025 (*MS*) | 10.1287/mnsc.2023.00566 |
| Jermann 2025 (*JME*) | 10.1016/j.jmoneco.2025.103808 |
| Chod et al. 2023 (*JFE*) | 10.1016/j.jfineco.2023.04.011 |
| Cong et al. 2025 (*JCF*) | 10.1016/j.jcorpfin.2025.102800 |
| Catalini et al. 2022 (*ARFE*) | 10.1146/annurev-financial-111621-101151 |
| Lyons & Viswanath-Natraj 2023 (*JIMF*) | 10.1016/j.jimonfin.2022.102777 |
| Klages-Mundt & Minca 2022 (*Math. Finance*) | 10.1111/mafi.12357 |
| Hui et al. 2025 (*JIMF*) | 10.1016/j.jimonfin.2025.103280 |
| Dierks & Seuken 2022 (*MS*) | 10.1287/mnsc.2020.3907 |
| Dierks et al. 2024 (SIGMETRICS) | 10.1145/3652963.3655089 |
| Liwang et al. 2022 (*IEEE TSC*) | 10.1109/TSC.2021.3070746 |
| Alshater et al. 2026 (*Front. Blockchain*) | 10.3389/fbloc.2025.1644115 |
| Lin et al. 2025 (*IEEE Network*) | 10.1109/MNET.2024.3487924 |
| Ruiz-Ogarrio 2026 (*FRL*) | 10.1016/j.frl.2025.109115 |
| Sadykhov et al. 2023 (*Front. Blockchain*) | 10.3389/fbloc.2023.1298330 |
| Fitzi et al. 2022, Ofelimos (CRYPTO) | 10.1007/978-3-031-15979-4_12 |
| Fang et al. 2023, Proof-of-Learning (EuroS&P) | 10.1109/EuroSP57164.2023.00052 |
| Xing 2026, SIT futures | arXiv:2603.21690 |
| Liu X. et al. 2026, energy-to-token | arXiv:2605.11733 |
| Vellaisamy et al. 2026, request/token energy | arXiv:2608.28044 |
