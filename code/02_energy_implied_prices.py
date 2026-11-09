"""Energy-implied prices of LLM queries and crypto assets, 2025-09-23 .. 2026-09-22.
Author: Erhan Senlik. All inputs are read from files held in resources/ or data/.
Monte Carlo over energy uncertainty; N draws per day. Seed fixed.
"""
import json, csv, glob, os, datetime as dt
import numpy as np, pandas as pd

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
R = os.path.join(BASE, 'resources', 'snapshots')
D = os.path.join(BASE, 'data')
rng = np.random.default_rng(20260923)
N = 4000
days = pd.date_range('2025-09-23', '2026-09-22', freq='D')

# ---------- FX (ECB): USD per EUR, CNY per EUR, TRY per EUR -> CNY/USD, TRY/USD ----------
fx = pd.read_csv(os.path.join(R, 'electricity', 'ecb_eurofxref-hist_2026-09-22.csv'), usecols=['Date', 'USD', 'CNY', 'TRY'])
fx['Date'] = pd.to_datetime(fx['Date']); fx = fx.set_index('Date').sort_index().astype(float)
fx = fx.reindex(pd.date_range('2025-09-01', '2026-09-22')).ffill().loc[days]
cny_usd = fx['CNY'] / fx['USD']; try_usd = fx['TRY'] / fx['USD']

# ---------- Electricity c(t), USD/kWh ----------
# USA: EIA EPM Table 5.3, industrial (primary) and commercial (sensitivity), cents/kWh, monthly
eia_ind = {'2025-09': 9.02, '2025-10': 8.65, '2025-11': 8.44, '2025-12': 8.53, '2026-01': 9.29, '2026-02': 8.95,
           '2026-03': 8.58, '2026-04': 8.66, '2026-05': 8.71, '2026-06': 9.17}
eia_com = {'2025-09': 13.99, '2025-10': 13.49, '2025-11': 13.19, '2025-12': 13.63, '2026-01': 13.64, '2026-02': 14.37,
           '2026-03': 13.92, '2026-04': 13.51, '2026-05': 13.54, '2026-06': 14.19}
def monthly_to_daily(m):
    s = pd.Series({d: m.get(d.strftime('%Y-%m'), np.nan) for d in days})
    flag = s.isna(); return s.ffill(), flag   # Jul-Sep 2026 not yet published -> carried forward (flagged)
us_ind, us_flag = monthly_to_daily(eia_ind); us_ind = us_ind / 100
us_com, _ = monthly_to_daily(eia_com); us_com = us_com / 100
# Turkiye: EPIAS monthly arithmetic mean PTF, TL/MWh (reports Sep 2025 - Aug 2026)
ptf = {'2025-09': 2729.02, '2025-10': 2739.50, '2025-11': 2784.10, '2025-12': 2973.04, '2026-01': 2894.92,
       '2026-02': 2078.20, '2026-03': 1620.32, '2026-04': 921.06, '2026-05': 590.90, '2026-06': 1240.16,
       '2026-07': 2699.61, '2026-08': 2907.81}
tr_tl, tr_flag = monthly_to_daily(ptf)                  # Sep 2026 carried forward from Aug (flagged)
tr = tr_tl / 1000 / try_usd                             # USD/kWh
# China: provincial large-industrial tariffs, CNY/kWh, Qiu et al. (2024) Table II (static; Taiwan and Xizang excluded)
cn_tariffs = np.array([0.6198, 0.677, 0.5559, 0.45, 0.5346, 0.6261, 0.5417, 0.6302, 0.5394, 0.6105, 0.5858, 0.6117,
                       0.6437, 0.5866, 0.6068, 0.6193, 0.5286, 0.647, 0.469, 0.3582, 0.6086, 0.548, 0.5502, 0.671,
                       0.6242, 0.679, 0.363, 0.532, 0.6217, 0.6057])
cn_med = np.median(cn_tariffs) / cny_usd
elec = pd.DataFrame({'US_industrial': us_ind, 'US_commercial': us_com, 'China_median': cn_med,
                     'China_min': cn_tariffs.min() / cny_usd, 'China_max': cn_tariffs.max() / cny_usd, 'Turkiye_PTF': tr,
                     'US_carried_forward': us_flag, 'TR_carried_forward': tr_flag}, index=days)

# ---------- LLM: rolling flagship prices (OpenRouter archive), USD per 1M tokens ----------
fl = pd.read_csv(os.path.join(D, 'llm_rolling_flagships.csv'))
fl['date'] = pd.to_datetime(fl['snapshot'].astype(str).str[:8], format='%Y%m%d')
fl = fl[fl.flagship_openrouter_id != 'NONE']
L_IN, L_OUT = 500, 300          # standard query (Oviedo et al. 2026): 500 input, 300 median output tokens
llm = {}
for dev, g in fl.groupby('developer'):
    g = g.sort_values('date').set_index('date')
    q = (L_IN * g['in_usd_M'] + L_OUT * g['out_usd_M']) / 1e6          # USD per standard query
    s = q.reindex(q.index.union(days)).sort_index().ffill().loc[days]  # step function; NaN before first snapshot with a model
    llm[dev] = s
llm = pd.DataFrame(llm)
models = pd.DataFrame({dev: g.sort_values('date').set_index('date')['flagship_openrouter_id'].reindex(
    g.sort_values('date').set_index('date').index.union(days)).ffill().loc[days] for dev, g in fl.groupby('developer')})
# energy per standard query, Wh, facility boundary: lognormal, median 0.31, IQR 0.16-0.60 (Oviedo et al. 2026, >200B models)
mu_q = np.log(0.31); sd_q = (np.log(0.60) - np.log(0.16)) / (2 * 0.6745)
Eq = np.exp(rng.normal(mu_q, sd_q, N)) / 1000                          # kWh per query

# ---------- Crypto ----------
def cg(name):
    d = json.load(open(os.path.join(R, 'crypto', f'cg_{name}.json')))
    p = pd.Series({pd.Timestamp(dt.datetime.utcfromtimestamp(t / 1000).date()): v for t, v in d['prices']})
    m = pd.Series({pd.Timestamp(dt.datetime.utcfromtimestamp(t / 1000).date()): v for t, v in d['market_caps']})
    p = p[~p.index.duplicated(keep='last')].reindex(days).ffill(); m = m[~m.index.duplicated(keep='last')].reindex(days).ffill()
    return p, m / p
px = {}; supply = {}
for k, n in [('BTC', 'bitcoin'), ('ETH', 'ethereum'), ('SOL', 'solana'), ('XRP', 'ripple')]:
    px[k], supply[k] = cg(n)
px = pd.DataFrame(px); supply = pd.DataFrame(supply)
# BTC network power, GW (CBECI): daily to 2026-03-22, then linear to 2026-09-23 stats value (flagged)
cb = pd.read_csv(os.path.join(D, 'cbeci_daily_2025-09-01_2026-03-22.csv'), parse_dates=['date']).set_index('date')
end = pd.Series({'guess_power_GW': 17.31, 'min_power_GW': 8.87, 'max_power_GW': 33.3}, name=pd.Timestamp('2026-09-23'))
cb = pd.concat([cb[['guess_power_GW', 'min_power_GW', 'max_power_GW']], end.to_frame().T])
cb = cb.reindex(cb.index.union(days)).interpolate('time').loc[days]
btc_imputed = pd.Series(days > pd.Timestamp('2026-03-22'), index=days)
BTC_PER_DAY = 52244 / 364.9855 * 3.125                                  # issuance, BTC/day (mempool.space block heights)
def tri(lo, mode, hi, n): return rng.triangular(lo, mode, hi, n)
# annual network energy, kWh/yr (PoS / consensus chains): ETH CCAF 2026 range; SOL point scaled by ETH relative range; XRP two estimates
E_ann = {'ETH': tri(1.26e6, 7.87e6, 11.49e6, N), 'SOL': 13.48e6 * tri(1.26 / 7.87, 1.0, 11.49 / 7.87, N),
         'XRP': rng.uniform(189_603, 479_169, N)}

# ---------- Monte Carlo per day ----------
rows = []
for d in days:
    r = {'date': d}
    for dev in llm.columns:
        if np.isnan(llm.at[d, dev]): continue
        pi = llm.at[d, dev] / Eq                                          # USD per kWh
        r[f'pi_{dev}_med'], r[f'pi_{dev}_p05'], r[f'pi_{dev}_p95'] = np.percentile(pi, [50, 5, 95])
    P = cb.loc[d]
    gw = tri(P.min_power_GW, P.guess_power_GW, P.max_power_GW, N)
    e_btc = gw * 1e6 * 24 / BTC_PER_DAY                                   # kWh per newly issued BTC
    pi_btc = px.at[d, 'BTC'] / e_btc
    r['E_BTC_kWh_med'] = np.median(e_btc)
    r['pi_BTC_med'], r['pi_BTC_p05'], r['pi_BTC_p95'] = np.percentile(pi_btc, [50, 5, 95])
    for k in ['ETH', 'SOL', 'XRP']:
        e = E_ann[k] / supply.at[d, k]                                    # kWh per coin in circulation per year
        pi = px.at[d, k] / e
        r[f'E_{k}_kWh_per_coin_yr_med'] = np.median(e)
        r[f'pi_{k}_med'], r[f'pi_{k}_p05'], r[f'pi_{k}_p95'] = np.percentile(pi, [50, 5, 95])
    rows.append(r)
res = pd.DataFrame(rows).set_index('date')
out = res.join(elec).join(px.add_prefix('price_')).join(llm.add_prefix('usd_per_query_'))
out['BTC_energy_imputed'] = btc_imputed
out.to_csv(os.path.join(D, 'daily_panel.csv'))
models.to_csv(os.path.join(D, 'daily_flagship_models.csv'))
print('rows', len(out)); print(out.filter(like='_med').describe().T[['min', '50%', 'max']].round(3).to_string())
