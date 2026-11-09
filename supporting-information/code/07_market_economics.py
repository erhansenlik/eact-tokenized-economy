"""Transparent annual scenarios, not forecasts. Erhan Şenlik."""
from pathlib import Path
import math
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

BASE = Path(__file__).resolve().parents[1]


def venue(u, assets, turnover, fee_bps, extra_cost):
    """USD/year; assets are newly accessible, excluding rewrapped existing volume."""
    values = (u, assets, turnover, fee_bps, extra_cost)
    if not all(math.isfinite(v) for v in values) or u < -1 or min(values[1:]) < 0:
        raise ValueError('Invalid market scenario')
    volume = 1e12 * (1 + u) + assets * turnover
    custody = assets * 0.5 / 1e4
    revenue = volume * fee_bps / 1e4 + custody
    cost = 20e6 + volume * 0.2 / 1e4 + extra_cost
    return dict(volume_USD=volume, revenue_USD=revenue, cost_USD=cost,
                profit_USD=revenue-cost, revenue_change_pct=(revenue/100e6-1)*100,
                profit_change_USD=revenue-cost-60e6)


def ai_demand(price_ratio, elasticity, capacity_ratio=math.inf):
    if not 0 < price_ratio or not math.isfinite(price_ratio) or not math.isfinite(elasticity) or elasticity < 0 or capacity_ratio <= 0 or math.isnan(capacity_ratio):
        raise ValueError('Invalid demand scenario')
    quantity = min(price_ratio ** (-elasticity), capacity_ratio)
    return quantity, price_ratio * quantity


def growth(exposure, adoption, saving, implementation):
    if not all(math.isfinite(x) and 0 <= x <= 1 for x in (exposure, adoption, saving, implementation)):
        raise ValueError('Growth inputs must be fractions between zero and one')
    return exposure * adoption * saving - implementation


def service_surplus(capacity=math.inf):
    """Illustrative USD/year surplus; efficient allocation under a capacity cap."""
    q, revenue_ratio = ai_demand(.7, 1.5, capacity)
    consumer = 1e6 * (3 * (q ** (1/3) - 1) - (.7*q - 1))
    producer = 1e6 * ((.7-.42)*q - (1-.6)) - 50000
    resource = 1e6 * (3*(q**(1/3)-1) - (.42*q-.6)) - 50000
    return dict(capacity='Unconstrained' if math.isinf(capacity) else f'{capacity}x',
                quantity_ratio=q, revenue_ratio=revenue_ratio,
                consumer_gain_USD=consumer, producer_gain_USD=producer,
                total_surplus_USD=resource)


def welfare():
    """Separate incidence exercise; channel weights are assumptions, not estimates."""
    wages=np.array([.10,.15,.20,.25,.30]); consumption=np.array([.15,.18,.20,.22,.25])
    capital=np.array([0,.01,.04,.15,.80]); transfers=np.array([.40,.30,.20,.10,0])
    incomes=np.array([12000,24000,40000,70000,180000])
    rows=[]
    for name,w,c,profit,tax in [('Broad diffusion',.3,.4,.3,.1),('Concentrated',.1,.1,.8,0)]:
        gains=1e9*(w*wages+c*consumption+(profit-tax)*capital+tax*transfers)
        for j,gain in enumerate(gains):
            per=gain/200000
            rows.append(dict(scenario=name,quintile=j+1,baseline_income_USD=incomes[j],
                             benefit_USD=gain,benefit_per_household_USD=per,
                             income_equivalent_gain_pct=100*per/incomes[j],
                             benefit_share_pct=gain/1e7))
    return pd.DataFrame(rows)


def main():
    data = BASE/'data'; figures = BASE/'manuscript'/'figures'
    data.mkdir(exist_ok=True); figures.mkdir(exist_ok=True)
    welfare().to_csv(data/'table_welfare.csv',index=False)
    pd.DataFrame([service_surplus(),service_surplus(1.2)]).to_csv(data/'table_service_surplus.csv',index=False)
    assumptions = [('Downside', .02, 10e9, .5, .7, 15e6),
                   ('Central', .25, 50e9, 2., .8, 8e6),
                   ('Expansion', .35, 100e9, 2., .9, 6e6)]
    rows = []
    for name,u,assets,turnover,fee,extra in assumptions:
        rows.append(dict(scenario=name, net_existing_volume_uplift=u, new_assets_USD=assets,
                         annual_turnover=turnover, fee_bps=fee, extra_annual_cost_USD=extra,
                         **venue(u,assets,turnover,fee,extra)))
    pd.DataFrame(rows).to_csv(data/'table_market_scenarios.csv',index=False)
    ai = []
    for elasticity in [.5,1.,1.5,2.]:
        for capacity in [math.inf,1.2]:
            q,r = ai_demand(.7,elasticity,capacity)
            ai.append(dict(elasticity=elasticity,capacity='Unconstrained' if math.isinf(capacity) else '1.2x',
                           price_ratio=.7,quantity_ratio=q,revenue_ratio=r,energy_ratio=.7*q))
    pd.DataFrame(ai).to_csv(data/'table_ai_demand.csv',index=False)
    macro=[]
    for name,share,adoption,saving,impl in [('Low',.1,.25,.1,.002),('Central',.2,.5,.15,.003),('High',.3,.75,.2,.005)]:
        net=growth(share,adoption,saving,impl)
        macro.append(dict(scenario=name,task_cost_share=share,adoption=adoption,cost_saving=saving,
                          implementation_share=impl,net_output_level_gain=net,
                          equivalent_annual_gain_10y=(1+net)**.1-1))
    pd.DataFrame(macro).to_csv(data/'table_ai_growth.csv',index=False)
    u = np.linspace(0,.8,161); fees = np.linspace(.5,1.1,121)
    profits=np.array([[venue(x,50e9,2,fee,8e6)['profit_change_USD']/1e6 for x in u] for fee in fees])
    fig,ax=plt.subplots(figsize=(7,4.3),layout='constrained')
    im=ax.pcolormesh(u*100,fees,profits,cmap='RdBu',vmin=-60,vmax=60,shading='auto',rasterized=True)
    ax.contour(u*100,fees,profits,levels=[0],colors='black',linewidths=1)
    ax.scatter([25],[.8],color='black',marker='x'); ax.annotate('Central scenario',(25,.8),xytext=(30,.66))
    ax.set(xlabel='Net increase in existing-asset annual volume (%)',ylabel='Net transaction fee (basis points)',
           title='Change in annual operating profit: illustrative venue')
    fig.colorbar(im,ax=ax,label='USD million relative to baseline')
    for ext in ['pdf','png']: fig.savefig(figures/f'fig5_market_profit.{ext}',dpi=180)
    from turkish_publication import localize_figure
    localize_figure(fig)
    for ext in ['pdf','png']: fig.savefig(figures/f'fig5_market_profit_tr.{ext}',dpi=180)
    plt.close(fig)
    print(pd.DataFrame(rows).to_string(index=False))
    print(pd.DataFrame(macro).to_string(index=False))

if __name__=='__main__': main()
