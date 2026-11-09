"""Explicit hypothetical claim, valuation-error and fund-arbitrage calculations."""
from pathlib import Path
import json
import math
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

BASE = Path(__file__).resolve().parents[1]

def calculate():
    machine = sum(30000 / 1.1**t for t in range(1,6)) + 20000 / 1.1**5
    machine_stress = sum(24000 / 1.1**t for t in range(1,6)) + 20000 / 1.1**5
    royalty = sum((.05*1e6-10000) / 1.15**t for t in range(1,6))
    rate_error = 400000 * .005 / .06
    before, after = math.hypot(40000,rate_error), math.hypot(10000,rate_error)
    result = dict(shop_value=24000/.06,shop_stress=21600/.07,
                  machine_value=machine,machine_stress=machine_stress,
                  machine_residual_pv=20000/1.1**5,machine_rent_only=machine-20000/1.1**5,
                  illiquid_net_assets_ratio=90e6/90e6,
                  post_creation_nav=(90e6+1e6)/(9e6+100000),
                  stale_nav_premium=10.30/10-1,executable_premium=10.30/10.40-1,
                  stale_nav_creation_pnl=100000*(10.30-10.40),
                  royalty_value=royalty,royalty_stress=royalty/2,
                  machine_decline_pct=100*(1-machine_stress/machine),
                  uncertainty_before=before,uncertainty_after=after,
                  uncertainty_reduction_pct=100*(1-after/before),
                  nav=(40e6+25e6+25e6+10e6-10e6)/9e6,
                  arbitrage_low_cost=100000*(10.30-10)-.01*1e6,
                  arbitrage_high_cost=100000*(10.30-10)-.04*1e6,
                  volatility_low_correlation=.2*math.sqrt(.25+.75/25),
                  volatility_high_correlation=.2*math.sqrt(.8+.2/25),
                  concentration=.9**2+100*(.1/100)**2)
    return result

def main():
    r=calculate()
    (BASE/'data/claim_valuation.json').write_text(json.dumps(r,indent=2)+'\n')
    # Annuity closed forms independently check the dated cash-flow sums.
    assert math.isclose(r['machine_value'],30000*(1-1.1**-5)/.1+20000/1.1**5)
    assert math.isclose(r['royalty_value'],40000*(1-1.15**-5)/.15)
    assert math.isclose(r['nav']*9e6,90e6)
    assert math.isclose(r['arbitrage_low_cost'],20000,abs_tol=1e-6)
    assert math.isclose(r['arbitrage_high_cost'],-10000,abs_tol=1e-6)
    for tr in [False,True]:
        plt.rcParams.update({'font.family':'DejaVu Sans','pdf.fonttype':42})
        fig,axes=plt.subplots(2,1,figsize=(7.3,5.6),layout='constrained',gridspec_kw={'height_ratios':[1,1.25]})
        a,b=axes;a.axis('off')
        boxes=(['Doğrulanmış haklar\nKira / donanım / patent','Varlık havuzu\n100 milyon $ varlık\n10 milyon $ yükümlülük','9 milyon fon birimi\nNAV = 10 $'] if tr else ['Verified claims\nRent / equipment / patent','Asset pool\n$100m assets\n$10m liabilities','9 million fund units\nNAV = $10'])
        for x,txt in zip([.15,.5,.85],boxes):
            a.text(x,.6,txt,ha='center',va='center',fontsize=10,bbox=dict(boxstyle='round,pad=.6',fc='#f5f8fa',ec='#235789'))
        for start,end in [(.29,.35),(.65,.73)]:
            a.annotate('',xy=(end,.6),xytext=(start,.6),arrowprops=dict(arrowstyle='->',color='#235789'))
        a.text(.5,.05,'A: Likit olmayan hak havuzu; ETF uygunluğu gösterilmez.' if tr else 'A: Illiquid claim pool; ETF eligibility is not established.',ha='center',fontsize=10)
        labels=['%1 toplam maliyet','%4 toplam maliyet'] if tr else ['1% all-in cost','4% all-in cost']
        bars=b.bar(labels,[r['arbitrage_low_cost']/1000,r['arbitrage_high_cost']/1000],color=['#007f73','#a33737'],width=.45)
        b.bar_label(bars,fmt='%.0f',padding=4);b.axhline(0,color='#52616b',lw=.8);b.set_ylim(-17,28)
        b.set_ylabel('Bin USD' if tr else 'USD thousand')
        b.set_title('B: Ayrı likit sepet; 100,000 pay, NAV 10, fiyat 10.30 USD' if tr else 'B: Separate liquid basket; 100,000 units, NAV 10, price 10.30 USD',fontsize=9)
        fig.suptitle('Fon oluşturma ve arbitrajın maliyet sınırı' if tr else 'Fund formation and the cost constraint on arbitrage',fontsize=12)
        name='fig11_fund_formation'+('_tr' if tr else '')
        for ext in ['pdf','png']:fig.savefig(BASE/'manuscript/figures'/f'{name}.{ext}',dpi=210,bbox_inches='tight')
        plt.close(fig)

if __name__=='__main__':main()
