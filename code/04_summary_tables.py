"""Summary statistics for the manuscript. Author: Erhan Senlik."""
import os, numpy as np, pandas as pd
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = os.path.join(BASE, 'data')
df = pd.read_csv(os.path.join(D, 'daily_panel.csv'), parse_dates=['date']).set_index('date')
devs = ['Anthropic', 'OpenAI', 'Google', 'Meta', 'SpaceXAI', 'Alibaba', 'Moonshot', 'Z.ai', 'Xiaomi']
regions = {'USA (industrial)': 'US_industrial', 'China (median tariff)': 'China_median', 'Türkiye (PTF)': 'Turkiye_PTF'}
out = []
for a in devs + ['BTC']:
    pi = df[f'pi_{a}_med'].dropna()
    row = {'asset': a, 'days': len(pi), 'pi_median': pi.median(), 'pi_min': pi.min(), 'pi_max': pi.max()}
    for rn, col in regions.items():
        mu = pi / df.loc[pi.index, col] - 1
        row[f'mu_{rn}'] = mu.median()
    out.append(row)
t1 = pd.DataFrame(out)
t1.to_csv(os.path.join(D, 'table_markups.csv'), index=False)
# cross-developer dispersion of pi per day (LLM only, days with >= 8 developers)
P = df[[f'pi_{d}_med' for d in devs]]
ok = P.notna().sum(axis=1) >= 8
disp = (P[ok].max(axis=1) / P[ok].min(axis=1))
# coefficient of variation over time: fiat query price (median across developers) vs electricity series
def cv(s): s = s.dropna(); return s.std() / s.mean()
q_med = df[[f'usd_per_query_{d}' for d in devs]].median(axis=1)
cvs = {'LLM query price, cross-developer median': cv(q_med), 'USA industrial electricity': cv(df.US_industrial),
       'China median tariff (FX only)': cv(df.China_median), 'Türkiye PTF (USD)': cv(df.Turkiye_PTF), 'BTC price': cv(df.price_BTC)}
with open(os.path.join(D, 'summary.txt'), 'w') as f:
    f.write(t1.round(3).to_string(index=False) + '\n\n')
    f.write(f'Cross-developer max/min ratio of energy-implied price (days with >=8 developers, n={ok.sum()}): '
            f'median {disp.median():.1f}, min {disp.min():.1f}, max {disp.max():.1f}\n')
    f.write('Pooled LLM markup over US industrial electricity, median over developer-days: '
            f'{(P.div(df.US_industrial, axis=0) - 1).stack().median():.0f}\n\n')
    f.write('Coefficient of variation over the window:\n' + '\n'.join(f'  {k}: {v:.3f}' for k, v in cvs.items()) + '\n')
print(open(os.path.join(D, 'summary.txt')).read())
