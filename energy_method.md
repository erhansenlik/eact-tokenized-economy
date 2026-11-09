# Proposed Method — Energy Accounting for LLM Tokens and Crypto Tokens

**Author:** Erhan Şenlik, Hacettepe University, Chemical Engineering Department

*Draft v0.1, 2026-09-23. No data has been collected and nothing has been measured. This document proposes the method only; the decision points in §7 need author approval before any data collection.*

*Citation rule (author, 2026-09-23): a work may be cited only if a full-text copy is held in `resources/`. Works marked **[no copy]** below cannot be cited until a copy is obtained.*

## 1. Idea

Both an LLM token and a crypto token consume energy when they are produced, and both have an observable market price. If each price is divided by its energy content, both assets are expressed in one physical unit, the kilowatt-hour. This yields three measurable quantities:

1. **Energy-implied price** of each asset: the money paid per kWh embodied in it.
2. **Energy parity** between assets: how many units of one asset carry the same energy as one unit of the other.
3. **Markup over electricity**: how far each asset's energy-implied price lies above the cost of the electricity itself. This gives an empirical value for the overhead factor μ in the EACT price equation $P(t)=E_0\,c(t)\,(1+\mu(t))$.

## 2. Notation

| Symbol | Meaning | Unit |
|---|---|---|
| $p_{m,i}(t)$ | Listed API price of model $m$, token type $i \in \{\text{in}, \text{out}\}$ | USD / token |
| $e_{m,i}(t)$ | Energy per token of model $m$, type $i$, at the facility boundary (PUE-adjusted) | kWh / token |
| $P_c(t)$ | Market price of crypto asset $c$ | USD / coin |
| $E_c(t)$ | Energy attributed to one unit of $c$ (allocation rule in §4) | kWh / coin |
| $c(t)$ | Electricity cost index | USD / kWh |

## 3. LLM side: energy per token $e_{m,i}$

Three estimation tiers are proposed, used in order of availability.

**Tier A — direct measurement (open-weight models).** Run the model on known hardware. Log GPU power (NVML) and CPU/DRAM power (RAPL), and separate the prefill phase (input tokens) from the decode phase (output tokens). Multiply by a facility PUE to reach the facility boundary. This follows the benchmarking approach of TokenPowerBench (Niu et al., 2026) and the prefill/decode decomposition of Vellaisamy et al. (2026), which reports a fixed per-request prefill cost plus a marginal per-token decode cost.

$$e_{m,i} = \frac{\text{PUE}\cdot\int_{\text{phase } i} P_{\text{node}}(\tau)\,d\tau}{n_i}$$

**Tier B — bottom-up estimate (closed models).** When a provider's hardware cannot be measured, estimate from token throughput, node power and utilisation. This follows the framework of Oviedo et al. (2026), which reports a median of 0.31 Wh per query (IQR 0.16–0.60) for frontier models on H100 nodes.

$$e_{m,i} \approx \frac{\text{PUE}\cdot P_{\text{node}}\cdot u}{\text{throughput}_{m,i}\;[\text{tokens/h}]}$$

**Tier C — published values.** Use values reported in the literature (Fernandez et al., 2025; Fadel Argerich & Patiño-Martínez, 2024; Wilhelm et al., 2025), each carried with its reported range.

**Rule:** $e_{m,i}$ is never derived from price, because that would make the energy-implied price circular.

## 4. Crypto side: energy per coin $E_c$

**Proof-of-work (e.g., Bitcoin).** Network energy over a period $\Delta t$, divided by the coins that period produced:

$$E_c = \frac{H(\Delta t)\cdot \eta(\Delta t)\cdot \Delta t\cdot \text{PUE}_{\text{mining}}}{N_c(\Delta t)}$$

where $H$ is the network hash rate, $\eta$ is the fleet-average efficiency (J/hash) and $N_c$ is the newly issued coins.

Allocation is the critical choice (§7, decision D3). Energy can be attributed:

- per newly issued coin (issuance-based),
- per coin in circulation, or
- per transaction.

Each rule gives a different $E_c$. Allocating energy per transaction is known to be contested in the literature.

**Proof-of-stake (e.g., Ethereum after 2022).** Energy is roughly node count × average node power × Δt. Since issuance is not tied to energy, $E_c$ per coin is very small and allocation is again a modelling choice.

**Data sources (to be obtained):**

- Cambridge Bitcoin Electricity Consumption Index **[no copy]**
- de Vries et al., Bitcoin energy studies **[no copy]**
- CCRI reports on Ethereum energy after the Merge **[no copy]**

None of these may be cited until copies are held in `resources/`.

## 5. Derived quantities

- Energy-implied price, LLM: $\pi_{m,i}(t) = p_{m,i}(t) / e_{m,i}(t)$ (USD/kWh)
- Energy-implied price, crypto: $\pi_c(t) = P_c(t) / E_c(t)$ (USD/kWh)
- Markup over electricity: $\mu_x(t) = \pi_x(t)/c(t) - 1$ for any asset $x$
- Energy parity: $q_{m,c}(t) = e_{m,i}(t)/E_c(t)$ (coins carrying the energy of one LLM token)
- Price parity: $r_{m,c}(t) = p_{m,i}(t)/P_c(t)$. The ratio $r/q$ measures how differently the two markets value the same unit of energy.

## 6. Uncertainty and update schedule

- **Uncertainty.** Every energy input is carried as a range (reported IQR or measurement error), not as a point value. The derived quantities are computed by Monte Carlo over those ranges and reported as median and 5th–95th percentile.
- **Update schedule** (matches the author's specification):

| Input | Update |
|---|---|
| Prices $p$, $P$, $c$ | Daily |
| Energy intensities $e$, $E$ | Monthly |
| Model, hardware or protocol change | Immediately, as an event |

- **Traceability.** Each parameter set is versioned with its date and source, and every source must have a copy in `resources/`.

## 7. Decisions needed before data collection

- **D1 — Model set.** Which LLMs to include, for example one open-weight model (Tier A) and three to five closed API models (Tier B).
- **D2 — Crypto set.** For example Bitcoin (PoW) and Ethereum (PoS), plus one other.
- **D3 — Crypto energy allocation rule.** Per issued coin, per coin in circulation, or per transaction.
- **D4 — Electricity cost index $c(t)$.** A single global average, a regional wholesale price (e.g., US or EU), or the Turkish tariff.
- **D5 — Time window.** For example the last 12 months, daily.
- **D6 — Boundary.** Energy at the chip, at the server, or at the facility (PUE-adjusted). Facility boundary is proposed.

**What the result will decide.** Whether energy-implied prices of LLM tokens are stable enough over time, relative to crypto tokens and to electricity, to justify energy as the unit of account in EACT. It will also give a measured range for μ to use in the simulation instead of an assumed value.

## Sources cited (copies held in `resources/`)

- Fadel Argerich, M., & Patiño-Martínez, M. (2024). *IEEE Access*. doi:10.1109/ACCESS.2024.3409745
- Fernandez, J., et al. (2025). ACL 2025. doi:10.18653/v1/2025.acl-long.1563
- Niu, C., et al. (2026). TokenPowerBench. AAAI-26. doi:10.1609/aaai.v40i38.40535
- Oviedo, F., et al. (2026). *Joule*. doi:10.1016/j.joule.2026.102430 (copy: arXiv version 2509.20241)
- Vellaisamy, P., et al. (2026). arXiv:2608.28044
- Wilhelm, P., et al. (2025). EuroMLSys 2025. doi:10.1145/3721146.3721953 (copy: arXiv version 2603.20224)
