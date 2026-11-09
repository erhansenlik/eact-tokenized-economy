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
        for name in ['main.tex','market_valuation.tex']:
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
        self.assertAlmostEqual(r['arbitrage_low_cost']-r['arbitrage_high_cost'],30000)
        self.assertAlmostEqual(r['concentration'],.8101)
        self.assertLess(r['uncertainty_after'],r['uncertainty_before'])
        self.assertLess(r['volatility_low_correlation'],r['volatility_high_correlation'])
        for folder in ['tokenized_economy','tokenized_economy_tr']:
            body=(BASE/'manuscript'/folder/'market_valuation.tex').read_text()
            for key in ['machine_value','machine_stress','royalty_value','royalty_stress']:
                self.assertIn(f'{r[key]:,.2f}',body)

if __name__=='__main__':unittest.main()
