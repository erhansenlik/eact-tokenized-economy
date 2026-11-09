"""Publication figures from existing scenario outputs; no new empirical estimates."""
from pathlib import Path
from turkish_publication import localize_figure
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

BASE=Path(__file__).resolve().parents[1]
OUT=BASE/'manuscript/figures'
BLUE='#235789'; TEAL='#007f73'; GOLD='#ad6500'; RED='#a33737'; GRAY='#52616b'
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':9,'axes.spines.top':False,'axes.spines.right':False,'pdf.fonttype':42})

def box(ax,x,y,w,h,title,body,color=BLUE):
    ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle='round,pad=0.012',facecolor='#f5f8fa',edgecolor=color,lw=1.2))
    ax.text(x+w/2,y+h-.035,title,ha='center',va='top',weight='bold',color=color,fontsize=9)
    ax.text(x+w/2,y+h/2-.02,body,ha='center',va='center',fontsize=8.4,linespacing=1.5)

def arrow(ax,a,b,color=GRAY):
    ax.annotate('',xy=b,xytext=a,arrowprops=dict(arrowstyle='->',color=color,lw=1.2,shrinkA=2,shrinkB=2))

def save(fig,name):
    for ext in ['pdf','png']:fig.savefig(OUT/f'{name}.{ext}',dpi=210,bbox_inches='tight',facecolor='white')
    localize_figure(fig)
    for ext in ['pdf','png']:fig.savefig(OUT/f'{name}_tr.{ext}',dpi=210,bbox_inches='tight',facecolor='white')
    plt.close(fig)

def canvas(height):
    fig,ax=plt.subplots(figsize=(7.3,height));ax.set(xlim=(0,1),ylim=(0,1));ax.axis('off');return fig,ax

def main():
    OUT.mkdir(exist_ok=True)
    fig,ax=canvas(5.0)
    for x,title,body in [(0.02,'PHYSICAL RESOURCE','Home / stored oil\nRoad / compute capacity'),(.36,'ENFORCEABLE CLAIM','Ownership / rental income\nDelivery / timed use'),(.70,'TOKEN RECORD','Holder and quantity\nLocation and maturity\nPerformance conditions')]:
        box(ax,x,.70,.28,.24,title,body)
    arrow(ax,(.30,.82),(.36,.82));arrow(ax,(.64,.82),(.70,.82))
    for x,title,body,c in [(0.02,'PERFORMANCE CHECK','Custody and title\nMetering and capacity',TEAL),(.36,'SETTLEMENT','Eligibility and payment\nReconcile obligations',TEAL),(.70,'DELIVERY','Service or asset delivered\nClaim exercised / retired',TEAL)]:
        box(ax,x,.30,.28,.24,title,body,c)
    arrow(ax,(.84,.70),(.16,.54));arrow(ax,(.30,.42),(.36,.42));arrow(ax,(.64,.42),(.70,.42))
    ax.text(.5,.13,'Economic test: additional useful surplus versus a conventional digital system',ha='center',weight='bold',color=BLUE)
    ax.text(.5,.05,'A transferable record does not create housing, oil or physical capacity.',ha='center',fontsize=8.5)
    save(fig,'fig6_claims_process')

    fig,ax=canvas(4.7)
    box(ax,.02,.70,.28,.23,'1. DEFINE SERVICE','Quality, latency, availability\nReference energy ceiling')
    box(ax,.36,.70,.28,.23,'2. METER + AUDIT','Successful workload\ne = 0.00031 kWh / workload')
    box(ax,.70,.70,.28,.23,'3. CALCULATE BILL','E0 = 1 kWh; c = $0.10/kWh\n1 + markup = 20')
    arrow(ax,(.30,.81),(.36,.81));arrow(ax,(.64,.81),(.70,.81))
    box(ax,.02,.28,.43,.25,'BASELINE','Debit J = 0.00031 EACT\nPrice P = $2/EACT\nBill J × P = $0.000620',TEAL)
    box(ax,.55,.28,.43,.25,'30% LOWER MEASURED ENERGY','Debit J = 0.000217 EACT\nSame index and multiplier\nBill J × P = $0.000434',TEAL)
    arrow(ax,(.84,.70),(.77,.53));arrow(ax,(.50,.70),(.24,.53))
    ax.text(.5,.14,'Pass-through requires unchanged quality, an updated meter and no offsetting markup.',ha='center',fontsize=8.1)
    ax.text(.5,.055,'Illustrative contract. If energy is only 5% of full cost, a 30% energy saving cuts full cost by 1.5%.',ha='center',fontsize=7.8,color=RED)
    save(fig,'fig7_eact_billing')

    d=pd.read_csv(BASE/'data/table_global_economy.csv').set_index('iso3')
    assert d.index.is_unique and (d.annual_financing_equivalent_USD>0).all()
    np.testing.assert_allclose(d.incremental_token_equivalent_USD,.25*d.annual_financing_equivalent_USD)
    fig,(a,b)=plt.subplots(1,2,figsize=(7.3,4.7),gridspec_kw={'width_ratios':[1,1.1]},layout='constrained')
    a.axis('off');a.set(xlim=(0,1),ylim=(0,1));world=d.loc['WLD']
    steps=[('Observed 2023 world imports',f'${world.imports_USD/1e12:.3f} trillion'),('Released capital stock',f'${world.capital_release_USD/1e9:.3f} billion'),('Annual financing equivalent',f'${world.annual_financing_equivalent_USD/1e9:.3f} billion'),('Token-specific annual share',f'${world.incremental_token_equivalent_USD/1e9:.3f} billion')]
    for i,(title,value) in enumerate(steps):
        y=.78-i*.23;box(a,.03,y,.93,.17,title,value,BLUE if i==0 else TEAL)
        if i<3:arrow(a,(.50,y),(.50,y-.06))
    countries=d.drop('WLD').sort_values('annual_financing_equivalent_USD');y=np.arange(len(countries))
    b.barh(y,countries.annual_financing_equivalent_USD/1e6,color='#bccbd6',label='All process improvement')
    b.barh(y,countries.incremental_token_equivalent_USD/1e6,color=TEAL,label='Assumed token-specific share')
    b.set(yticks=y,yticklabels=countries.index,xlabel='USD million per year',title='Country financing equivalents')
    b.legend(fontsize=7,loc='lower right');b.grid(axis='x',alpha=.2);b.set_axisbelow(True)
    fig.suptitle('Assumptions: 25% coverage × 2 days saved × 8% annual rate; 25% incremental share',fontsize=8.2)
    save(fig,'fig8_inventory_transmission')

    A=pd.read_csv(BASE/'data/assumed_input_output_matrix.csv',index_col=0)
    r=pd.read_csv(BASE/'data/table_network_prices.csv')
    np.testing.assert_allclose(np.linalg.solve(np.eye(3)-A.to_numpy().T,r.direct_cost_change_pct),r.network_price_change_pct)
    fig,(a,b)=plt.subplots(1,2,figsize=(7.3,3.8),layout='constrained')
    a.imshow(A,cmap='Blues',vmin=0,vmax=.25)
    for i in range(3):
        for j in range(3):a.text(j,i,f'{A.iloc[i,j]:.2f}',ha='center',va='center',color='white' if A.iloc[i,j]>.17 else BLUE)
    a.set(xticks=range(3),xticklabels=['Energy','Logistics','Manufact.'],yticks=range(3),yticklabels=A.index,xlabel='Purchasing sector',ylabel='Supplying sector',title='Assumed input coefficients A')
    y=np.arange(3)
    b.barh(y-.18,-r.direct_cost_change_pct,.32,label='Direct cost reduction',color='#bccbd6')
    b.barh(y+.18,-r.network_price_change_pct,.32,label='With input propagation',color=BLUE)
    b.set(yticks=y,yticklabels=['Energy','Logistics','Manufact.'],xlabel='Reduction (%)',title='Price response at full pass-through')
    for i,v in enumerate(-r.network_price_change_pct):b.text(v+.06,i+.18,f'{v:.2f}',va='center',fontsize=8)
    b.set_xlim(0,5.0);b.legend(loc='lower right',fontsize=7);b.grid(axis='x',alpha=.2);b.set_axisbelow(True)
    fig.suptitle(r'$\Delta p=(I-A^{T})^{-1}\Delta v$   |   Illustrative network, not estimated country multipliers',fontsize=9)
    save(fig,'fig9_network_prices')

    w=pd.read_csv(BASE/'data/table_welfare.csv');fig,(a,b)=plt.subplots(2,1,figsize=(7.3,5.5),gridspec_kw={'height_ratios':[1,1.4]},layout='constrained')
    a.axis('off');a.set(xlim=(0,1),ylim=(0,1))
    box(a,.27,.70,.46,.27,'NET DISTRIBUTABLE SURPLUS','Separate exercise: $1 billion per year')
    for x,title,body in [(.015,'WAGES','Worker compensation'),(.27,'PRICES','Purchasing-power gain'),(.525,'OWNERSHIP','Net capital income'),(.78,'TRANSFERS','Tax-financed receipts')]:
        box(a,x,.08,.20,.30,title,body,TEAL);arrow(a,(.50,.70),(x+.10,.38))
    x=np.arange(5)
    for dx,name,color in [(-.18,'Broad diffusion',TEAL),(.18,'Concentrated',GOLD)]:
        q=w[w.scenario==name].sort_values('quintile');assert len(q)==5
        np.testing.assert_allclose(q.benefit_USD.sum(),1e9)
        bars=b.bar(x+dx,q.benefit_per_household_USD,.34,label=name,color=color)
        b.bar_label(bars,fmt='%.0f',fontsize=8,padding=3)
    b.set(xticks=x,xticklabels=['Lowest 20%','Q2','Q3','Q4','Highest 20%'],ylabel='USD per household per year',ylim=(0,4100))
    b.legend(loc='upper left',fontsize=8);b.grid(axis='y',alpha=.2);b.set_axisbelow(True)
    fig.suptitle('Distribution depends on channel shares and ownership; transition losses are additional',fontsize=9)
    save(fig,'fig10_welfare_channels')

if __name__=='__main__':main()
