"""Energy and compute cost of training a DeepSeek-V3-scale LLM in Turkiye vs USA and China.
Author: Erhan Senlik. Sources: DeepSeek-AI (2024) arXiv:2412.19437 (2.788M H800 GPU-hours; USD 2/GPU-hour rental
assumption); Oviedo et al. (2026) node power (8-GPU node Pmax 10.2 kW; utilisation lognormal P5-P95 0.4-0.9 Pmax,
centre 0.7) and PUE (lognormal P5-P95 1.05-1.40). Electricity: 12-month means from data/daily_panel.csv.
Scale multipliers x1, x3, x10 are sensitivity cases, not estimates of any specific model."""
import os, numpy as np, pandas as pd
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
df = pd.read_csv(os.path.join(BASE, 'data', 'daily_panel.csv'), parse_dates=['date']).set_index('date')
rng = np.random.default_rng(7); N = 100_000
GPUH = 2.788e6; RENT = 2.0; P_GPU_MAX = 10.2 / 8                    # kW per GPU at Pmax
def lognorm_p5p95(center, p5, p95, n):
    s = (np.log(p95) - np.log(p5)) / (2 * 1.645); return np.exp(rng.normal(np.log(center), s, n))
u = np.clip(lognorm_p5p95(0.7, 0.4, 0.9, N), 0, 1)
pue = lognorm_p5p95(np.sqrt(1.05 * 1.40), 1.05, 1.40, N)
E = GPUH * P_GPU_MAX * u * pue                                         # kWh
c = {'Türkiye (PTF mean)': df.Turkiye_PTF.mean(), 'USA (industrial mean)': df.US_industrial.mean(),
     'China (median tariff)': df.China_median.mean()}
rows = []
for k in [1, 3, 10]:
    for reg, price in c.items():
        ecost = E * k * price
        rows.append({'scale': f'x{k}', 'region': reg, 'energy_GWh_median': np.median(E * k) / 1e6,
                     'energy_cost_MUSD_median': np.median(ecost) / 1e6, 'energy_cost_MUSD_p05': np.percentile(ecost, 5) / 1e6,
                     'energy_cost_MUSD_p95': np.percentile(ecost, 95) / 1e6, 'compute_rent_MUSD': GPUH * k * RENT / 1e6,
                     'energy_share_of_total_median': np.median(ecost / (GPUH * k * RENT))})
t = pd.DataFrame(rows); t.to_csv(os.path.join(BASE, 'data', 'table_training_cost.csv'), index=False)
print({k: round(v, 4) for k, v in c.items()}); print(t.round(3).to_string(index=False))
