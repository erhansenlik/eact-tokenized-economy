import importlib.util
from pathlib import Path
import unittest
import json
import hashlib
import numpy as np
import pandas as pd

BASE=Path(__file__).resolve().parents[1]
def module(name):
    spec=importlib.util.spec_from_file_location(name,BASE/'code'/name)
    mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod);return mod

class EconomicsTests(unittest.TestCase):
    def test_market_accounting(self):
        m=module('07_market_economics.py')
        baseline=m.venue(0,0,0,1,0)
        self.assertEqual(baseline['profit_USD'],60e6)
        central=m.venue(.25,50e9,2,.8,8e6)
        self.assertAlmostEqual(central['revenue_USD'],110.5e6)
        self.assertAlmostEqual(central['profit_USD'],55.5e6)
        self.assertAlmostEqual(m.venue(.325,50e9,2,.8,8e6)['profit_USD'],60e6)
        self.assertAlmostEqual(m.venue(.11875,50e9,2,.8,8e6)['revenue_USD'],100e6)
        with self.assertRaises(ValueError): m.venue(0,-1,1,1,0)
    def test_surplus_and_incidence(self):
        m=module('07_market_economics.py')
        for cap in [1,1.2,float('inf')]:
            r=m.service_surplus(cap)
            self.assertAlmostEqual(r['consumer_gain_USD']+r['producer_gain_USD'],r['total_surplus_USD'])
        self.assertAlmostEqual(m.service_surplus(1.2)['producer_gain_USD'],-114000)
        w=m.welfare()
        for _,group in w.groupby('scenario'):
            self.assertAlmostEqual(group.benefit_USD.sum(),1e9,delta=1e-5)
        self.assertAlmostEqual(w.iloc[0].benefit_per_household_USD,650)
        self.assertAlmostEqual(w.iloc[5].benefit_per_household_USD,125)
        self.assertGreater((180000+3475)/(12000+125),15)
        self.assertLess((180000+1750)/(12000+650),15)

    def test_ai_limits(self):
        m=module('07_market_economics.py')
        self.assertAlmostEqual(m.ai_demand(.7,1)[1],1)
        self.assertAlmostEqual(m.ai_demand(.7,1.5,1.2)[1],.84)
        self.assertAlmostEqual(m.growth(.2,.5,.15,.003),.012)
        with self.assertRaises(ValueError): m.ai_demand(0,1)
    def test_market_clearing_and_index(self):
        m=module('06_simulation.py'); result=m.run(np.full(m.T,.1),0)
        self.assertEqual(result['R2/R5 market clearing']['rationing_days'][0],0)
        self.assertAlmostEqual(result['E1 EACT index']['price_over_cost'][0],2)
        self.assertLess(result['E1 EACT index']['log_return_vol'][0],1e-12)
        repeated=m.run(np.full(m.T,.1),0)
        for key in result:
            np.testing.assert_array_equal(result[key]['budget_CV'],repeated[key]['budget_CV'])
        with self.assertRaises(ValueError): m.run(np.full(m.T,-1),0)
    def test_archived_sources(self):
        root=BASE/'resources/market_structure_2026-11-10'
        records=json.loads((root/'sources.json').read_text())
        verified=[r for r in records if r['status'].startswith('archived;')]
        self.assertGreaterEqual(len(verified),12)
        for row in verified:
            self.assertEqual(len(row['sha256']),64)
            self.assertTrue(row['url'].startswith('https://'))
            if (root/row['file']).exists():
                self.assertEqual(hashlib.sha256((root/row['file']).read_bytes()).hexdigest(),row['sha256'])
    def test_panel_integrity(self):
        p=pd.read_csv(BASE/'data/daily_panel.csv')
        self.assertEqual(len(p),365); self.assertFalse(p.date.duplicated().any())
        for col in ['US_industrial','China_median','Turkiye_PTF']:
            self.assertTrue((p[col]>0).all())
        for col in p.columns:
            if col.endswith('_p05'):
                stem=col[:-4]; valid=p[col].notna()
                self.assertTrue((p.loc[valid,col]<=p.loc[valid,stem+'_med']).all())
                self.assertTrue((p.loc[valid,stem+'_med']<=p.loc[valid,stem+'_p95']).all())

if __name__=='__main__': unittest.main()
