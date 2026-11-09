"""Pricing-regime simulation with an energy-anchored unit of account (EACT).
Author: Erhan Senlik. Seed fixed. Reads data/daily_panel.csv (electricity paths) and data/table_training_cost.csv.

Model (daily, 365 days, M Monte Carlo paths):
  energy per query     e_t = e0 * (1 - eta)^(t/365)               eta: annual efficiency gain (scenario)
  provider unit cost   C_t = e_t * c_t * (1 + kappa)               kappa: non-energy cost per unit energy cost,
                                                                     calibrated from Table 4 (rent / energy - 1)
  reference demand     D_t = D0 * exp(g_d t/365) * exp(x_t),  x_t Ornstein-Uhlenbeck (log-demand shocks)
  capacity             K_t = K0 * exp(g_k t/365)
  demand at price p    Q_t(p) = D_t * (p / p_ref,t)^(-elasticity),  p_ref,t = C_t (1 + m)
Regimes (all prices in USD per query; EACT regimes are quoted in energy units and settled at c_t):
  R1  fixed list price, revised every 91 days to C (1+m)
  R2/R5 market clearing: p solves Q(p) = K, floored at C. With truthful bids and homogeneous providers the
        utilisation-based spot rule (R2) and the uniform-price call auction (R5) give the same price in this model,
        so they are reported as one regime.
  E1  EACT index: p = e_t * c_t * (1 + mu_bar), mu_bar = (1+kappa)(1+m) - 1 fixed; e_t revised monthly
Metrics per path: CV of the fiat cost of a fixed workload (1 query/day); detrended log-price volatility; mean price/cost; served volume / Q(p_ref)
(common volume metric); share of days with rationing (Q(p) > K).
"""
import os, numpy as np, pandas as pd
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = os.path.join(BASE, 'data')
panel = pd.read_csv(os.path.join(D, 'daily_panel.csv'), parse_dates=['date']).set_index('date')
tc = pd.read_csv(os.path.join(D, 'table_training_cost.csv'))
M, T = 1000, len(panel)
t = np.arange(T)
# calibration
x1 = tc[tc.scale == 'x1'].set_index('region')
kappa_lo = (x1.loc['USA (industrial mean)', 'compute_rent_MUSD'] / x1.loc['USA (industrial mean)', 'energy_cost_MUSD_p95']) - 1
kappa_hi = (x1.loc['USA (industrial mean)', 'compute_rent_MUSD'] / x1.loc['USA (industrial mean)', 'energy_cost_MUSD_p05']) - 1
E0_Q = 0.31e-3                                   # kWh per standard query (Oviedo et al. 2026, median)
m, elast = 1.0, 1.5                              # margin over full cost; demand elasticity
g_d, g_k = np.log(2.0), np.log(1.8)              # demand doubles, capacity x1.8 per year
paths_c = {'USA industrial': panel.US_industrial.values, 'Turkiye PTF': panel.Turkiye_PTF.values}

def run(c, eta, *, elasticity=1.5, revision_days=30, seed=20260924):
    c = np.asarray(c, dtype=float)
    if c.shape != (T,) or not np.all(np.isfinite(c)) or np.any(c <= 0):
        raise ValueError("Electricity must contain one finite positive value per day")
    if not 0 <= eta < 1 or not np.isfinite(elasticity) or elasticity <= 0 or not isinstance(revision_days, int) or revision_days < 1:
        raise ValueError("Invalid efficiency, elasticity or revision interval")
    rng = np.random.default_rng(seed)
    elast = elasticity
    kappa = rng.uniform(kappa_lo, kappa_hi, (M, 1))
    e_true = E0_Q * (1 - eta) ** (t / 365)
    e_pub = e_true[(t // revision_days) * revision_days]                         # published monthly
    C = e_true * c * (1 + kappa)                           # (M,T)
    x = np.zeros((M, T)); z = rng.normal(0, 0.08, (M, T))
    for i in range(1, T): x[:, i] = x[:, i - 1] * (1 - 0.1) + z[:, i]
    Dm = np.exp(g_d * t / 365 + x); K = (1 / 0.7) * np.exp(g_k * t / 365) * np.ones((M, 1))   # initial utilisation 0.7
    pref = C * (1 + m)
    Q = lambda p: Dm * (p / pref) ** (-elast)
    out = {}
    # R1
    rev = (t // 91) * 91; p1 = pref[:, rev]
    # R2/R5 : Q(p)=K  ->  p = pref * (Dm/K)^(1/elast); floor at cost
    p5 = np.maximum(pref * (Dm / K) ** (1 / elast), C)
    # E1
    mu_bar = (1 + kappa) * (1 + m) - 1
    p6 = e_pub * c * (1 + mu_bar)
    # Ignore roundoff at the clearing equality Q(p)=K.
    for name, p in [('R1 fixed list', p1), ('R2/R5 market clearing', p5), ('E1 EACT index', p6)]:
        q = Q(p); served = np.minimum(q, K)
        cv = p.std(axis=1) / p.mean(axis=1)
        lp = np.log(p); X = np.vstack([np.ones(T), t]).T; beta = np.linalg.lstsq(X, lp.T, rcond=None)[0]
        resid = lp - (X @ beta).T; dcv = resid.std(axis=1)          # detrended log-price volatility
        out[name] = {'budget_CV': np.percentile(cv, [50, 5, 95]), 'detrended_vol': np.percentile(dcv, [50, 5, 95]),
                     'log_return_vol': np.percentile(np.diff(lp, axis=1).std(axis=1), [50, 5, 95]),
                     'price_over_cost': np.percentile((p / C).mean(axis=1), [50, 5, 95]),
                     'volume_vs_reference': np.percentile(served.sum(axis=1) / np.minimum(Q(pref), K).sum(axis=1), [50, 5, 95]),
                     'rationing_days': np.percentile((q > K * (1 + 1e-10)).mean(axis=1), [50, 5, 95])}
    return out

if __name__ == '__main__':
    rows = []
    for cname, c in paths_c.items():
        for eta in [0.0, 0.3, 0.6]:
            res = run(c, eta)
            for reg, met in res.items():
                r = {'electricity': cname, 'eta': eta, 'regime': reg}
                for k, v in met.items():
                    r[k] = v[0]; r[k + '_p05'] = v[1]; r[k + '_p95'] = v[2]
                rows.append(r)
    df = pd.DataFrame(rows); df.to_csv(os.path.join(D, 'table_simulation.csv'), index=False)
    print(f'kappa range {kappa_lo:.1f}-{kappa_hi:.1f}')
    print(df[['electricity', 'eta', 'regime', 'budget_CV', 'detrended_vol', 'price_over_cost', 'volume_vs_reference', 'rationing_days']].round(3).to_string(index=False))
