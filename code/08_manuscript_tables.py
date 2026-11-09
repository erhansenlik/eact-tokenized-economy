"""Render manuscript tables directly from computed CSVs."""
from pathlib import Path
import pandas as pd

BASE=Path(__file__).resolve().parents[1]
D=BASE/'data'; OUT=BASE/'manuscript'/'tokenized_economy'

def table(path, caption, columns, rows, label=""):
    text=[r'\begin{table}[htbp]\centering\small',r'\caption{'+caption+'}'+(r'\label{'+label+'}' if label else ''),
          r'\begin{tabular}{'+'l'+'r'*(len(columns)-1)+r'}\toprule',
          ' & '.join(columns)+r' \\\midrule']
    text += [' & '.join(row)+r' \\' for row in rows]
    text += [r'\bottomrule\end{tabular}',r'\end{table}']
    path.write_text('\n'.join(text)+'\n')

s=pd.read_csv(D/'table_market_scenarios.csv')
table(OUT/'results_tables.tex','Calculated venue outcomes; USD million except volume (USD trillion).',
      ['Scenario','Volume','Revenue','Cost','Profit'],
      [[r.scenario,f'{r.volume_USD/1e12:.3f}',f'{r.revenue_USD/1e6:.2f}',f'{r.cost_USD/1e6:.2f}',f'{r.profit_USD/1e6:.2f}'] for r in s.itertuples()])
s=pd.read_csv(D/'table_ai_growth.csv')
table(OUT/'growth_table.tex','Task-cost scenarios; inputs and gains in percent. Annualized gains assume a ten-year transition.',
      ['Case','$s$','$a$','$z$','$i$','Level gain','Annual gain'],
      [[r.scenario]+[f'{getattr(r,k)*100:.3f}' for k in ['task_cost_share','adoption','cost_saving','implementation_share','net_output_level_gain','equivalent_annual_gain_10y']] for r in s.itertuples()])
s=pd.read_csv(D/'table_ai_demand.csv')
table(OUT/'demand_table.tex','AI service response to a 30 percent price cut. All outcomes are ratios to baseline.',
      ['Elasticity','Capacity','$Q_1/Q_0$','$R_1/R_0$'],
      [[f'{r.elasticity:.1f}',r.capacity,f'{r.quantity_ratio:.3f}',f'{r.revenue_ratio:.3f}'] for r in s.itertuples()])
# Keep the inherited journal variants consistent with the corrected simulation.
s=pd.read_csv(D/'table_simulation.csv');rows=[]
for r in s.itertuples():
    if r.eta==.3: continue
    region='USA' if r.electricity.startswith('USA') else r'T\"urkiye'
    rows.append([region+f', $\\eta={r.eta:g}$',r.regime.replace('R2/R5 market clearing','R2/R5 clearing').replace('E1 EACT index','E1 EACT')]+[f'{getattr(r,k):.3f}' for k in ['detrended_vol','price_over_cost','volume_vs_reference','rationing_days']])
table(BASE/'manuscript'/'common'/'simulation_table.tex','Simulation medians over 1,000 paths. Floating-point equality at clearing is not rationing.',
      ['Index','Regime','Volatility','Price/cost','Volume','Rationing'],rows,label='tab:sim')

s=pd.read_csv(D/'table_welfare.csv')
b=s[s.scenario=='Broad diffusion'].reset_index();c=s[s.scenario=='Concentrated'].reset_index()
table(OUT/'welfare_table.tex','Annual purchasing-power-equivalent gain per household (USD), with relative gains in percent. Quintiles have equal populations; all inputs are hypothetical.',
      ['Quintile','Baseline income','Broad gain','Broad \%','Concentrated gain','Conc. \%'],
      [[str(i+1),f'{b.iloc[i].baseline_income_USD:,.0f}',f'{b.iloc[i].benefit_per_household_USD:.0f}',f'{b.iloc[i].income_equivalent_gain_pct:.2f}',f'{c.iloc[i].benefit_per_household_USD:.0f}',f'{c.iloc[i].income_equivalent_gain_pct:.2f}'] for i in range(5)])
s=pd.read_csv(D/'table_service_surplus.csv')
table(OUT/'surplus_table.tex','AI service surplus changes (USD thousand per year). Capacity rationing allocates service to the highest willingness to pay; external costs are excluded.',
      ['Capacity','Quantity ratio','Consumer gain','Producer gain','Total gain'],
      [[r.capacity,f'{r.quantity_ratio:.3f}',f'{r.consumer_gain_USD/1000:.2f}',f'{r.producer_gain_USD/1000:.2f}',f'{r.total_surplus_USD/1000:.2f}'] for r in s.itertuples()])

s=pd.read_csv(D/'table_global_economy.csv')
table(OUT/'global_baseline_table.tex','Official 2023 baselines: GDP and merchandise imports in USD billion, import/GDP ratio in percent. World is an independent aggregate, not the sum of the selected countries. Source: World Bank WDI.',
      ['Economy','GDP','Imports','Imports/GDP'],
      [[r.iso3,f'{r.gdp_USD/1e9:,.1f}',f'{r.imports_USD/1e9:,.1f}',f'{r.imports_gdp_pct:.2f}'] for r in s.itertuples()])
table(OUT/'global_finance_table.tex','Conditional inventory-financing equivalents (USD million): 25 percent coverage, two days saved, annual financing rate 8 percent; token-specific column assumes only one quarter is additional to ordinary digitalization. Before implementation costs.',
      ['Economy','Capital released','Annual equivalent','Token-specific'],
      [[r.iso3,f'{r.capital_release_USD/1e6:,.1f}',f'{r.annual_financing_equivalent_USD/1e6:,.2f}',f'{r.incremental_token_equivalent_USD/1e6:,.2f}'] for r in s.itertuples()],label='tab:globalfinance')
table(OUT/'global_fuel_table.tex','A hypothetical 20 percent uniform fuel-price increase at fixed quantities. Fuel shares are 2023 World Bank/UN Comtrade observations; price and terms-of-trade changes are calculated percentages, not CPI forecasts. Coverage is the recorded fuel classification.',
      ['Economy','Fuel/imports','Fuel/exports','Import price','Terms of trade'],
      [[r.iso3,f'{r.fuel_import_pct:.2f}',f'{r.fuel_export_pct:.2f}',f'{r.fuel_import_price_shock_pct:.2f}',f'{r.terms_trade_shock_pct:.2f}' if r.iso3!='WLD' else '--'] for r in s.itertuples()])
s=pd.read_csv(D/'table_global_costs.csv')
table(OUT/'global_cost_table.tex','Assumed production basket: net cost and customer price reductions in percent. Negative reductions mean increases. Pass-through is 60 percent; shocks are first-order sensitivities.',
      ['Case','Adoption','Cost reduction','Price reduction'],
      [[r.scenario,f'{100*r.adoption:.0f}\\%',f'{r.net_cost_reduction_pct:.2f}',f'{r.price_reduction_pct:.2f}'] for r in s.itertuples()])
s=pd.read_csv(D/'table_network_prices.csv')
table(OUT/'network_table.tex','Illustrative input-output propagation: changes in percent relative to unit baseline prices. Coefficients are assumed, not a national input-output calibration.',
      ['Sector','Direct cost change','Network price change'],
      [[r.sector,f'{r.direct_cost_change_pct:.2f}',f'{r.network_price_change_pct:.2f}'] for r in s.itertuples()])

s=pd.read_csv(D/'table_global_economy.csv')
table(OUT/'global_productivity_table.tex','GDP per employed person: 2023 World Bank baseline and the arithmetic equivalent of an assumed 3 percent improvement, in constant 2021 international dollars. This is neither wages nor a predicted AI effect; modeled employment and sector composition limit comparability.',
      ['Economy','Output per employed person','Assumed additional output'],
      [[r.iso3,f'{r.productivity_PPP:,.0f}',f'{r.productivity_gain3pct_PPP:,.0f}'] for r in s.itertuples()])
