# Literature Review — Round 1 (Primary Query, Scopus + Web of Science)

**Author:** Erhan Şenlik, Hacettepe University, Chemical Engineering Department

*Date: 2026-09-23. Access: Hacettepe University institutional access, via the Claude desktop built-in browser. Records were read from on-screen result lists only; no bulk export was performed.*

## 1. Query

**Scopus** (TITLE-ABS-KEY):

```
TITLE-ABS-KEY( ( "large language model*" OR llm OR "AI inference" OR "GPU comput*" OR "cloud comput*" OR "compute market*" )
 AND ( pricing OR "price mechanism" OR auction OR "market design" OR "unit of account" )
 AND ( tokeni?ation OR "crypto* token" OR blockchain OR "energy-backed" OR "energy-denominated" OR "energy-based pricing" ) )
 AND PUBYEAR > 2020
```

**Web of Science Core Collection** (Topic): the same three blocks, with `TS=( ... ) AND PY=(2021-2026)`.

## 2. Yield

| Database | Records | Sorted by | Screened |
|---|---|---|---|
| Scopus | 91 | Cited by (highest) | 91/91 (title level) |
| Web of Science | 74 | Times cited (highest) | 50/74 (title level; records 51–74 have ≤ 1 citation and were not listed) |

## 3. Title-level screening

Similarity to the EACT claim is scored as follows. 0 = unrelated. 1 = adjacent: pricing or auctioning of compute on blockchain, without an energy anchor and without LLM tokens. 2 = partially overlapping: covers either tokenized compute for AI/LLM inference or an energy-based cost unit. 3 = same claim.

### 3.1 Similarity 2 (partial overlap; full text required)

| # | Reference (as listed) | Venue | Year | Cites (Scopus) | Overlap |
|---|---|---|---|---|---|
| P1 | Gergov, Tsochev, Aleksieva-Petrova — Multi-Agent Reinforcement Learning for Decentralized Computational Resource Negotiation in a Tokenized Double-Auction Market | *Mathematics* 14(11):1828 (open access) | 2026 | 0 | Tokenized compute market with auction; closest to regime R5 |
| P2 | PolyLink: A Blockchain Based Decentralized Edge AI Platform for LLM Inference | IEEE Int. Conf. on Blockchain (Proc.) | 2025 | 2 | Blockchain market for LLM inference |
| P3 | Budget-Aware Cost-Efficient Edge AI Inference for Data Streams via Blockchain-Empowered Auctions | *IEEE Trans. Services Computing* | 2026 | 0 | Auction pricing of AI inference on blockchain |
| P4 | Francois, Banerjee, Amiruddin — The One-Token Model: A Measurement Architecture for Energy and Carbon-Aware AI Inference | IEEE ICSA-C 2026 | 2026 | 0 | Energy per token measurement; candidate source for e_{m,i} |
| P5 | Energy-based cost model of containers provisioning on clouds | *Int. J. Grid and Utility Computing* 13(6) | 2022 | 1 | Energy as the cost basis of cloud compute |
| P6 | Fair Outsourcing Paid in Fiat Money Using Blockchain | *IEEE Trans. Services Computing* | 2023 | 4 (WoS) | Unit-of-account choice (fiat vs. crypto) for outsourced compute |

### 3.2 Similarity 1 (adjacent; background and positioning)

| # | Reference (as listed) | Venue | Year | Cites |
|---|---|---|---|---|
| B1 | Fan et al. — Cloud/Edge Computing Resource Allocation and Pricing for Mobile Blockchain | *IEEE Trans. Computational Social Systems* 8(2) | 2021 | 102 (Scopus) |
| B2 | Applications of Auction and Mechanism Design in Edge Computing: A Survey | *IEEE Trans. Cognitive Commun. and Networking* 8(2) | 2022 | 98 (Scopus) |
| B3 | Blockchain-based Data Trading in Edge-cloud Computing Environment | *Information Processing & Management* 59(1) | 2022 | 73 (Scopus) |
| B4 | Blockchain based resource allocation in cloud and distributed edge computing: A survey | *Computer Communications* | 2023 | 36 (WoS) |
| B5 | Two-Level Stackelberg Game for IoT Computational Resource Trading Mechanism: A Smart Contract Approach | *IEEE Trans. Services Computing* 15(4) | 2022 | 36 (Scopus) |
| B6 | Combinatorial resources auction in decentralized edge-thing systems using blockchain and differential privacy | *Information Sciences* 607 | 2022 | 40 (Scopus) |
| B7 | Auction Theory and Game Theory Based Pricing of Edge Computing Resources: A Survey | *IEEE Internet of Things Journal* | 2025 | 16 (WoS) |
| B8 | Blockchain-enabled feedback-based combinatorial double auction for cloud markets | *Future Generation Computer Systems* 127 | 2022 | 16 (Scopus) |
| B9 | SDG-CDA: Stackelberg Differential Games and Combinatorial Double Auctions-Based Pricing Mechanism in Cloud-Edge Environment | *IEEE Internet of Things Journal* | 2025 | 2 (WoS) |
| B10 | TBCIM: Two-Level Blockchain-Aided Edge Resource Allocation Mechanism for Federated Learning Service Market | *IEEE Trans. Networking* | 2025 | 17 (WoS) |
| B11 | Incentive Mechanism Design for Trust-Driven Resources Trading in Computing Force Networks | *IEEE Trans. Network and Service Management* 22(1) | 2025 | 11 (Scopus) |
| B12 | Resource Management and Pricing for Cloud Computing Based Mobile Blockchain With Pooling | *IEEE Trans. Cloud Computing* 11(1) | 2023 | 15 (Scopus) |
| B13 | AWESOME: an auction and witness enhanced SLA model for decentralized cloud marketplaces | *J. Cloud Computing* 11(1) | 2022 | 8 (Scopus) |
| B14 | Blockchain-enabled auction for cloud resource provisioning: a survey on trust and economy | *Int. J. System Assurance Eng. and Management* | 2024 | 4 (Scopus) |
| B15 | Decentralized Computation Market for Stream Processing Applications | IEEE IC2E 2022 | 2022 | 1 |
| B16 | PROOF: Decentralized Platform for Verifiable Outsourced Computation | IEEE ICBC 2024 | 2024 | 0 |
| B17 | AI Oracle: A Blockchain-Powered Oracle for LLMs and AI Agents | Crypto Valley Conference 2025 | 2025 | 2 (WoS) |

### 3.3 Similarity 0

All other records. They fall into these groups: NLP tokenization, meaning text segmentation (e.g., "Tokenization efficiency … Ukrainian", "The Token Tax"); LLMs applied to smart-contract code; IoT, supply-chain and energy-trading blockchains with no compute pricing; conference proceedings front matter.

## 4. Preliminary observations (title level only)

1. No record at title level proposes an **energy-denominated unit of account for LLM/AI compute**. The literature prices compute through auctions, Stackelberg games or contracts, in fiat or native crypto tokens.
2. Energy appears in two separate strands: (a) energy-based cloud cost models (P5) and (b) per-token energy measurement for AI inference (P4). At title level, neither links energy to a tokenized unit of account.
3. Tokenized compute markets with auctions (P1, P3, B8, B9) are the closest body of work to regime R5. The EACT contribution has to be positioned against them.

## 5. Conditions, result, untested

- **Conditions:** one query; two databases; English terms only; 2021–2026; title-level screening by one reviewer (Claude).
- **Result:** 91 + 74 records; 6 partial-overlap, 17 adjacent, remainder unrelated; no same-claim record found.
- **Not tested:** abstracts and full texts; WoS records 51–74; IEEE Xplore and ScienceDirect; arXiv and SSRN preprints (19 Scopus preprints were flagged but not opened); secondary queries (energy-backed currencies, DePIN compute, energy per token); journal quartiles. The query requires a blockchain or tokenization term, so work on energy-denominated units that lacks those terms is **excluded by construction**. The novelty claim therefore **cannot yet be asserted**.
