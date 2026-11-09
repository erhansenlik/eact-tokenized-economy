"""Gaussian information sensitivities; inputs are assumptions, not fitted effects."""
from pathlib import Path
import math
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

BASE = Path(__file__).resolve().parents[1]

def posterior_variance(prior_sd, individual_sd, common_sd, observations):
    if not all(math.isfinite(x) for x in (prior_sd, individual_sd, common_sd, observations)):
        raise ValueError('Inputs must be finite')
    if min(prior_sd, individual_sd, observations) <= 0 or common_sd < 0:
        raise ValueError('Positive prior, individual error and count; nonnegative common error required')
    noise = common_sd**2 + individual_sd**2 / observations
    return 1 / (1 / prior_sd**2 + 1 / noise)

def main():
    rows = []
    for individual in (80000, 40000):
        for common in (0, 40000):
            for count in (1, 4, 25, 100):
                rows.append(dict(prior_sd_USD=100000, individual_sd_USD=individual,
                                 common_sd_USD=common, observations=count,
                                 posterior_sd_USD=math.sqrt(posterior_variance(100000, individual, common, count))))
    data = pd.DataFrame(rows)
    data.to_csv(BASE/'data/information_sensitivity.csv', index=False)
    table = data[(data.individual_sd_USD.eq(80000) & data.observations.ne(100)) |
                 (data.individual_sd_USD.eq(40000) & data.observations.eq(4))]
    for tr, folder in [(False, 'tokenized_economy'), (True, 'tokenized_economy_tr')]:
        caption = ('Bilgi duyarlılığı: varsayımsal standart sapmalar (ABD doları); önsel standart sapma 100,000.' if tr else
                   'Information sensitivity: assumed standard deviations (USD); prior standard deviation 100,000.')
        header = ('Gözlem sayısı & Bireysel hata & Ortak hata & Sonsal hata' if tr else
                  'Observations & Individual error & Common error & Posterior error')
        lines = [r'\begin{table}[htbp]\centering\small', r'\caption{'+caption+'}',
                 r'\label{tab:information}', r'\begin{tabular}{rrrr}\toprule', header+r' \\\midrule']
        for row in table.itertuples():
            lines.append(f'{row.observations:d} & {row.individual_sd_USD:,.0f} & {row.common_sd_USD:,.0f} & {row.posterior_sd_USD:,.2f}'+r' \\')
        lines += [r'\bottomrule\end{tabular}', r'\end{table}']
        (BASE/'manuscript'/folder/'information_table.tex').write_text('\n'.join(lines)+'\n')
        fig, ax = plt.subplots(figsize=(8,4.5))
        counts = np.geomspace(1, 100, 200)
        for common, style in [(0,'-'),(40000,'--')]:
            values = [math.sqrt(posterior_variance(100000,80000,common,m))/1000 for m in counts]
            label = (f'Ortak hata: {common/1000:.0f} bin dolar' if tr else f'Common error: USD {common/1000:.0f} thousand')
            ax.plot(counts,values,style,label=label,lw=2)
        floor = math.sqrt(1/(1/100000**2+1/40000**2))/1000
        ax.axhline(floor, color='grey', ls=':', label='Ortak hata tabanı' if tr else 'Common-error floor')
        ax.set(xscale='log', xlabel='Bağımsız gözlem sayısı' if tr else 'Number of independent observations',
               ylabel='Sonsal standart sapma (bin ABD doları)' if tr else 'Posterior standard deviation (USD thousands)')
        ax.legend(frameon=False); ax.grid(alpha=.2);fig.tight_layout()
        name='fig12_information_precision'+('_tr' if tr else '')
        for ext in ('pdf','png'):
            fig.savefig(BASE/'manuscript/figures'/f'{name}.{ext}',dpi=180)
        plt.close(fig)
    print(table.to_string(index=False))

if __name__ == '__main__':
    main()
