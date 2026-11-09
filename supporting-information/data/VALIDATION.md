# Calculation and document validation

Date: 10 November 2026. This is an internal reproducibility check, not independent peer review.

## Scope

The publication package contains two language editions and the supporting files used to generate them. Removed legacy drafts and unrelated datasets are not inputs. Full third-party reports are not redistributed. Official-data snapshots remain fixed to their documented retrieval dates; this revision does not claim that all historical series were downloaded anew.

## Checks

The 12 automated tests cover venue accounting, AI demand and capacity, surplus and household incidence, source metadata and available snapshot hashes, official-data missingness, stock/flow and incremental-benefit distinctions, input-output residuals, claim cash flows, fund creation and stale NAV, covariance-based diversification, Gaussian information precision, and bilingual structural/numerical consistency.

Independent calculations include a closed-form annuity for machinery rents, a covariance-matrix portfolio calculation, a gradient/covariance calculation for local valuation uncertainty, and inversion of the full signal covariance matrix for posterior information precision. These checks establish arithmetic consistency under the assumptions; they do not validate the assumed discount rates, demand elasticities or technology effects.

The final package is rebuilt in an isolated export containing only files intended for GitHub. Both PDFs compile without unresolved references/citations, missing-character or overfull-box warnings. Page layouts are visually reviewed, including the valuation, information, ETF and bibliography pages. The published editions contain 32 references and eight figures each.

## Selected results

| Calculation | Reproduced value |
|---|---:|
| Shop perpetuity | USD 400,000.00 |
| Machinery including residual ownership | USD 126,142.03 |
| Machinery rent-only claim | USD 113,723.60 |
| Five-year royalty contract | USD 134,086.20 |
| Initial / post-creation NAV in the liquid benchmark | USD 10.00 / USD 10.00 |
| Stale-NAV creation example, before fees | USD −10,000.00 |
| Posterior SD, 25 independent signals, no common error | USD 15,799.05 |
| Posterior SD, 25 signals, USD 40,000 common error SD | USD 39,565.79 |

## Remaining limits

No deployment, causal experiment, calibrated multi-country equilibrium or legal eligibility opinion is supplied. The literature review is targeted rather than systematic; originality has not been certified by an external plagiarism database or independent referee. Funding and competing-interest declarations require the author's confirmation before journal submission.
