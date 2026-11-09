"""2023 official-data exposures and explicitly assumed counterfactuals; no forecasts."""
from pathlib import Path
import json
import math
import numpy as np
import pandas as pd

BASE=Path(__file__).resolve().parents[1]
SOURCE=BASE/'resources/global_economy_2026-11-10'
COUNTRIES=['TUR','USA','CHN','DEU','IND','BRA','SAU','ZAF','WLD']
INDICATORS={'gdp_USD':'NY.GDP.MKTP.CD','imports_USD':'TM.VAL.MRCH.CD.WT',
            'exports_USD':'TX.VAL.MRCH.CD.WT','productivity_PPP':'SL.GDP.PCAP.EM.KD',
            'manufacturing_pct':'NV.IND.MANF.ZS','fuel_import_pct':'TM.VAL.FUEL.ZS.UN',
            'fuel_export_pct':'TX.VAL.FUEL.ZS.UN'}


def observations():
    rows={c:{'iso3':c,'year':2023} for c in COUNTRIES}
    for col,indicator in INDICATORS.items():
        content=json.loads((SOURCE/f'wb_{indicator}.json').read_text())
        if len(content)!=2 or content[0]['pages']!=1:raise ValueError('Incomplete World Bank response')
        seen=set()
        for r in content[1]:
            c=r['countryiso3code']
            if c not in rows or c in seen or r['date']!='2023' or r['indicator']['id']!=indicator:
                raise ValueError('Unexpected observation key')
            seen.add(c);rows[c]['country']=r['country']['value'];rows[c][col]=r['value']
        if seen!=set(COUNTRIES):raise ValueError('Missing country record')
    return pd.DataFrame(rows.values())


def inventory_saving(imports,adoption=.25,days=2,rate=.08,incremental_share=.25):
    if not all(math.isfinite(x) for x in (imports,adoption,days,rate,incremental_share)) or imports<0 or days<0 or not 0<=rate<=1 or not 0<=adoption<=1 or not 0<=incremental_share<=1:
        raise ValueError('Invalid inventory assumptions')
    released=imports*adoption*days/365
    return released,released*rate,released*rate*incremental_share


def production_cost(adoption=.5,pass_through=.6,oil_shock=0,fx_shock=0):
    if not all(math.isfinite(x) for x in (adoption,pass_through,oil_shock,fx_shock)) or not 0<=adoption<=1 or not 0<=pass_through<=1 or min(oil_shock,fx_shock)<0:
        raise ValueError('Invalid production scenario')
    # Savings shares are disjoint; all remaining inputs are held fixed.
    gross=adoption*(.30*.15+.10*.10+.10*.05+.05*.20)
    net=gross-.004-.15*oil_shock-.40*fx_shock
    return net,pass_through*net


def network_prices(A,direct):
    A=np.asarray(A,dtype=float);direct=np.asarray(direct,dtype=float)
    if A.ndim!=2 or A.shape[0]!=A.shape[1] or direct.shape!=(A.shape[0],) or not np.isfinite(A).all() or not np.isfinite(direct).all() or (A<0).any() or max(abs(np.linalg.eigvals(A)))>=1:
        raise ValueError('Invalid productive input-output system')
    return np.linalg.solve(np.eye(len(A))-A.T,direct)


def main():
    d=BASE/'data';df=observations()
    df['imports_gdp_pct']=100*df.imports_USD/df.gdp_USD
    calculated=[inventory_saving(x) for x in df.imports_USD]
    df[['capital_release_USD','annual_financing_equivalent_USD','incremental_token_equivalent_USD']]=calculated
    df['financing_equivalent_gdp_pct']=100*df.annual_financing_equivalent_USD/df.gdp_USD
    df['fuel_import_price_shock_pct']=.20*df.fuel_import_pct
    df['fuel_export_price_shock_pct']=.20*df.fuel_export_pct
    df['terms_trade_shock_pct']=100*((1+df.fuel_export_price_shock_pct/100)/(1+df.fuel_import_price_shock_pct/100)-1)
    df.loc[df.iso3=='WLD','terms_trade_shock_pct']=np.nan
    df['productivity_gain3pct_PPP']=.03*df.productivity_PPP
    df.to_csv(d/'table_global_economy.csv',index=False)
    costs=[]
    for name,a,o,f in [('Low adoption',.25,0,0),('Central',.5,0,0),('High adoption',.75,0,0),('Fuel shock',.5,.2,0),('FX shock',.5,0,.1),('Combined shock',.5,.2,.1)]:
        net,price=production_cost(a,.6,o,f)
        costs.append(dict(scenario=name,adoption=a,oil_shock=o,fx_shock=f,net_cost_reduction_pct=100*net,price_reduction_pct=100*price))
    pd.DataFrame(costs).to_csv(d/'table_global_costs.csv',index=False)
    A=np.array([[.10,.15,.12],[.05,.10,.08],[.05,.05,.20]])
    direct=np.array([-.01,-.02,-.03]);prices=network_prices(A,direct)
    pd.DataFrame(A,index=['Energy','Logistics','Manufacturing'],columns=['Energy','Logistics','Manufacturing']).to_csv(d/'assumed_input_output_matrix.csv')
    pd.DataFrame({'sector':['Energy','Logistics','Manufacturing'],'direct_cost_change_pct':100*direct,'network_price_change_pct':100*prices}).to_csv(d/'table_network_prices.csv',index=False)
    oil=[]
    for code in [156,842]:
        source=json.loads((SOURCE/f'un_oil_{code}.json').read_text());records=source['data']
        if source.get('error') or source['count']!=len(records) or len(records)!=2:raise ValueError('Incomplete oil response')
        for r in records:
            if r['reporterCode']!=code or r['period']!='2023' or r['cmdCode']!='2709' or r['partnerCode']!=0 or r['partner2Code']!=0 or r['customsCode']!='C00' or r['motCode']!=0:raise ValueError('Unexpected oil scope')
            oil.append(dict(reporter=code,flow=r['flowCode'],value_USD=r['primaryValue'],net_weight_kg=r['netWgt'],weight_estimated=r['isNetWgtEstimated'],shock20_USD=.2*r['primaryValue']))
    pd.DataFrame(oil).to_csv(d/'table_crude_oil.csv',index=False)
    examples={'housing_NOI_USD':20000,'housing_value_at_5pct':20000/.05,'housing_value_at_4_5pct':20000/.045,
              'road_daily_capacity':10000,'road_reserved_rights':8000,'road_right_fee_USD':2,'road_annual_gross_fees_USD':8000*2*365,
              'service_ULC_initial':20/10,'service_ULC_after':22/12,
              'inventory_breakeven_days_at_5bps_cost':365*.0005/(.25*.08),
              'token_only_breakeven_days_at_5bps_cost':365*.0005/(.25*.08*.25)}
    (d/'global_worked_examples.json').write_text(json.dumps(examples,indent=2)+'\n')
    print(df[['iso3','imports_gdp_pct','annual_financing_equivalent_USD','incremental_token_equivalent_USD','fuel_import_price_shock_pct','terms_trade_shock_pct']].to_string(index=False))
    print(pd.DataFrame(costs).to_string(index=False));print('Network price changes:',prices);print('Oil:',oil)

if __name__=='__main__':main()
