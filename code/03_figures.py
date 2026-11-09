"""Figures for the manuscript. Author: Erhan Senlik. Reads data/daily_panel.csv."""
import os, pandas as pd, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt, matplotlib.dates as mdates

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = os.path.join(BASE, 'data'); F = os.path.join(BASE, 'manuscript', 'figures'); os.makedirs(F, exist_ok=True)
df = pd.read_csv(os.path.join(D, 'daily_panel.csv'), parse_dates=['date']).set_index('date')
PAL = ['#2a78d6', '#eb6834', '#1baf7a', '#eda100', '#e87ba4', '#008300', '#4a3aa7']
INK, INK2, GRID = '#0b0b0b', '#52514e', '#e4e3df'
plt.rcParams.update({'font.size': 9, 'axes.edgecolor': INK2, 'axes.labelcolor': INK, 'xtick.color': INK2,
                     'ytick.color': INK2, 'axes.grid': True, 'grid.color': GRID, 'grid.linewidth': 0.6,
                     'axes.spines.top': False, 'axes.spines.right': False, 'lines.linewidth': 2})
def fmt(ax):
    ax.xaxis.set_major_locator(mdates.MonthLocator(interval=2)); ax.xaxis.set_major_formatter(mdates.DateFormatter('%b\n%Y'))
def save(fig, name):
    fig.tight_layout(); fig.savefig(os.path.join(F, name + '.pdf')); fig.savefig(os.path.join(F, name + '.png'), dpi=160); plt.close(fig)

elec_lo = df[['China_min', 'Turkiye_PTF', 'US_industrial']].min(axis=1)
elec_hi = df[['China_max', 'Turkiye_PTF', 'US_commercial']].max(axis=1)

# Fig 1: LLM energy-implied price per developer (rolling flagship), two panels
groups = {'Non-Chinese developers': ['Anthropic', 'OpenAI', 'Google', 'Meta', 'SpaceXAI'],
          'Chinese developers': ['Alibaba', 'Moonshot', 'Z.ai', 'Xiaomi']}
fig, axes = plt.subplots(1, 2, figsize=(7.2, 3.8), sharey=True)
for ax, (title, devs) in zip(axes, groups.items()):
    ax.fill_between(df.index, elec_lo, elec_hi, color='#b9b8b3', alpha=0.6, lw=0, label='Electricity (3 regions, range)')
    for i, dev in enumerate(devs):
        ax.plot(df.index, df[f'pi_{dev}_med'], color=PAL[i], label=dev, drawstyle='steps-post')
    ax.set_yscale('log'); ax.set_title(title, fontsize=9, color=INK); fmt(ax)
    ax.legend(fontsize=7, frameon=False, loc='upper center', bbox_to_anchor=(0.5, -0.2), ncol=2)
axes[0].set_ylabel('Energy-implied price (USD/kWh, median)')
save(fig, 'fig1_llm_energy_implied_price')

# Fig 2: BTC energy-implied price vs electricity (same unit, one axis)
fig, ax = plt.subplots(figsize=(7.2, 3.0))
ax.fill_between(df.index, df.pi_BTC_p05, df.pi_BTC_p95, color=PAL[1], alpha=0.18, lw=0, label='BTC, 5th-95th percentile')
ax.plot(df.index, df.pi_BTC_med, color=PAL[1], label='BTC, median (per newly issued coin)')
ax.plot(df.index, df.US_industrial, color=PAL[0], label='USA industrial (EIA)', drawstyle='steps-post')
ax.plot(df.index, df.China_median, color=PAL[2], label='China, provincial median tariff')
ax.plot(df.index, df.Turkiye_PTF, color=PAL[3], label='Türkiye day-ahead PTF (EPİAŞ)', drawstyle='steps-post')
imp = df.index[df.BTC_energy_imputed.astype(bool)]
ax.axvspan(imp.min(), imp.max(), color='#e4e3df', alpha=0.5, lw=0)
ax.text(imp.min(), ax.get_ylim()[1] * 0.98, ' BTC network power interpolated', va='top', fontsize=7, color=INK2)
ax.set_ylabel('USD/kWh'); fmt(ax); ax.legend(fontsize=7, frameon=False, loc='lower left', ncol=2)
save(fig, 'fig2_btc_vs_electricity')

# Fig 3: PoS / consensus chains, per coin in circulation (annualised) - log scale
fig, ax = plt.subplots(figsize=(7.2, 3.0))
for i, k in enumerate(['ETH', 'SOL', 'XRP']):
    ax.fill_between(df.index, df[f'pi_{k}_p05'], df[f'pi_{k}_p95'], color=PAL[i], alpha=0.15, lw=0)
    ax.plot(df.index, df[f'pi_{k}_med'], color=PAL[i], label=k)
ax.set_yscale('log'); ax.set_ylabel('USD per (kWh/yr per coin)'); fmt(ax)
ax.legend(fontsize=7, frameon=False, loc='upper right')
save(fig, 'fig3_pos_energy_implied_price')
print('ok')

# Fig 4: simulation results (dot plot, median with 5-95% whiskers)
sim = pd.read_csv(os.path.join(D, 'table_simulation.csv'))
regs = ['R1 fixed list', 'R2/R5 market clearing', 'E1 EACT index']
fig, axes = plt.subplots(1, 2, figsize=(7.2, 3.4))
for ax, (met, lab) in zip(axes, [('detrended_vol', 'Detrended log-price volatility'), ('price_over_cost', 'Price / full cost')]):
    ypos = 0; ticks = []; labels = []
    for el in ['USA industrial', 'Turkiye PTF']:
        for eta in [0.0, 0.3, 0.6]:
            for k, rg in enumerate(regs):
                r = sim[(sim.electricity == el) & (sim.eta == eta) & (sim.regime == rg)].iloc[0]
                ax.errorbar(r[met], ypos, xerr=[[r[met] - r[met + '_p05']], [r[met + '_p95'] - r[met]]], fmt='o', ms=4,
                            color=PAL[k], ecolor=PAL[k], elinewidth=1.2, capsize=0, label=rg if (el == 'USA industrial' and eta == 0.0) else None)
                ypos -= 1
            ticks.append(ypos + 2); labels.append(f"{'USA' if el.startswith('USA') else 'Türkiye'}, η={eta:.1f}"); ypos -= 0.8
    ax.set_yticks(ticks); ax.set_yticklabels(labels, fontsize=7); ax.set_xlabel(lab); ax.grid(axis='y', visible=False)
axes[1].set_yticklabels([])
h, l = axes[0].get_legend_handles_labels(); fig.legend(h, l, fontsize=7, frameon=False, loc='lower center', ncol=3)
fig.tight_layout(rect=[0, 0.07, 1, 1]); fig.savefig(os.path.join(F, 'fig4_simulation.pdf')); fig.savefig(os.path.join(F, 'fig4_simulation.png'), dpi=160); plt.close(fig)
print('ok4')
