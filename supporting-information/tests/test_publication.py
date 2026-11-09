"""Guard bilingual coverage and the new claim/fund accounting identities."""
from pathlib import Path
import importlib.util
import re
import unittest
from collections import Counter

BASE=Path(__file__).resolve().parents[1]

class PublicationTests(unittest.TestCase):
    def test_bilingual_structure(self):
        en=BASE/'manuscript/tokenized_economy';tr=BASE/'manuscript/tokenized_economy_tr'
        for name in ['main.tex','market_valuation.tex','information_model.tex','related_literature.tex']:
            a=(en/name).read_text();b=(tr/name).read_text()
            for pattern in [r'\\(?:citep|citet)\{([^}]+)\}',r'\\label\{([^}]+)\}',r'\\input\{([^}]+)\}']:
                self.assertEqual(Counter(re.findall(pattern,a)),Counter(re.findall(pattern,b)),name)
            for kind in ['equation','align']:
                pattern=rf'\\begin\{{{kind}\}}(.*?)\\end\{{{kind}\}}'
                self.assertEqual(re.findall(pattern,a,re.S),re.findall(pattern,b,re.S),name)
            self.assertEqual(len(re.findall(r'\\(?:sub)?section\*?\{',a)),len(re.findall(r'\\(?:sub)?section\*?\{',b)))
            figures=lambda s: re.findall(r'\\includegraphics\[[^]]+\]\{([^}]+)\}',s)
            self.assertEqual(figures(a),[s.replace('_tr.pdf','.pdf') for s in figures(b)])
        for source in en.glob('*table*.tex'):
            rows=lambda s:[re.findall(r'(?<![A-Za-z])[-\d][\d.,]*',line) for line in s.splitlines() if ' & ' in line]
            self.assertEqual(rows(source.read_text()),rows((tr/source.name).read_text()),source.name)

    def test_information_precision(self):
        spec=importlib.util.spec_from_file_location('information',BASE/'code/13_information_model.py')
        m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
        import numpy as np
        for common in [0,40000]:
            for count in [1,4,25]:
                covariance=80000**2*np.eye(count)+common**2*np.ones((count,count))
                precision=1/100000**2+np.ones(count)@np.linalg.solve(covariance,np.ones(count))
                result=m.posterior_variance(100000,80000,common,count)
                self.assertAlmostEqual(result*precision,1)
        self.assertAlmostEqual(m.posterior_variance(100000,80000,40000,25)**.5,39565.79446728828,places=4)
        for args in [(0,1,0,1),(1,0,0,1),(1,1,-1,1),(1,1,0,0),(1,1,0,float('nan'))]:
            with self.assertRaises(ValueError):m.posterior_variance(*args)
        floor=1/(1/100000**2+1/40000**2)
        self.assertGreater(m.posterior_variance(100000,80000,40000,10000),floor)

    def test_figure_labels_survive_redraw(self):
        spec=importlib.util.spec_from_file_location('publication',BASE/'code/turkish_publication.py')
        m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
        import matplotlib.pyplot as plt
        fig,ax=plt.subplots()
        ax.set_xticks([0,1],labels=['Energy','Lowest 20%'])
        ax.set_title('Central scenario')
        m.localize_figure(fig);fig.canvas.draw()
        self.assertEqual([t.get_text() for t in ax.get_xticklabels()],['Enerji','En alt %20'])
        self.assertEqual(ax.get_title(),'Merkez senaryo')
        plt.close(fig)

    def test_claim_values_and_fund(self):
        spec=importlib.util.spec_from_file_location('claims',BASE/'code/11_claim_valuation.py')
        m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);r=m.calculate()
        self.assertAlmostEqual(r['machine_value'],126142.02954343653)
        self.assertAlmostEqual(r['royalty_value'],134086.2039204561)
        self.assertAlmostEqual(r['nav']*9e6,90e6)
        self.assertAlmostEqual(r['machine_rent_only']+r['machine_residual_pv'],r['machine_value'])
        self.assertAlmostEqual(r['post_creation_nav'],r['nav'])
        self.assertGreater(r['illiquid_net_assets_ratio'],.15)
        self.assertGreater(r['stale_nav_premium'],0)
        self.assertLess(r['executable_premium'],0)
        self.assertAlmostEqual(r['stale_nav_creation_pnl'],-10000)
        # Independent annuity and covariance-matrix checks of the published examples.
        self.assertAlmostEqual(r['machine_rent_only'],30000*(1-1.1**-5)/.1)
        import numpy as np
        weights=np.ones(25)/25
        for rho,key in [(.25,'volatility_low_correlation'),(.8,'volatility_high_correlation')]:
            covariance=.2**2*((1-rho)*np.eye(25)+rho*np.ones((25,25)))
            self.assertAlmostEqual(float(weights@covariance@weights),r[key]**2)
        gradient=np.array([1/.06,-24000/.06**2])
        for sigma,key in [(2400,'uncertainty_before'),(600,'uncertainty_after')]:
            variance=float(gradient@np.diag([sigma**2,.005**2])@gradient)
            self.assertAlmostEqual(variance/r[key]**2,1)

        self.assertAlmostEqual(r['arbitrage_low_cost']-r['arbitrage_high_cost'],30000)
        self.assertAlmostEqual(r['concentration'],.8101)
        self.assertLess(r['uncertainty_after'],r['uncertainty_before'])
        self.assertLess(r['volatility_low_correlation'],r['volatility_high_correlation'])
        for folder in ['tokenized_economy','tokenized_economy_tr']:
            body=(BASE/'manuscript'/folder/'market_valuation.tex').read_text()
            for key in ['machine_value','machine_stress','royalty_value','royalty_stress']:
                self.assertIn(f'{r[key]:,.2f}',body)

if __name__=='__main__':unittest.main()
