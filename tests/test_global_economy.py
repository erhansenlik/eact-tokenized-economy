import unittest
import json
import hashlib
import importlib.util
from pathlib import Path
import numpy as np

BASE=Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location('global_economy',BASE/'code/09_global_economy.py')
m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)

class GlobalEconomyTests(unittest.TestCase):
    def test_official_data_and_missingness(self):
        d=m.observations().set_index('iso3')
        self.assertEqual(len(d),9)
        self.assertEqual(d.loc['TUR','imports_USD'],361967e6)
        self.assertTrue(np.isnan(d.loc['USA','manufacturing_pct']))
        self.assertTrue((d.gdp_USD>0).all())
        self.assertTrue(d.fuel_import_pct.between(0,100).all())
    def test_stock_flow_and_incrementality(self):
        stock,annual,token=m.inventory_saving(365e9)
        self.assertEqual(stock,500e6);self.assertEqual(annual,40e6);self.assertEqual(token,10e6)
        self.assertEqual(m.inventory_saving(365e9,incremental_share=0)[2],0)
        with self.assertRaises(ValueError):m.inventory_saving(1,adoption=2)
    def test_production_and_network(self):
        self.assertAlmostEqual(m.production_cost()[0],.031)
        self.assertAlmostEqual(m.production_cost(fx_shock=.1)[1],-.0054)
        A=np.array([[.1,.15,.12],[.05,.1,.08],[.05,.05,.2]])
        d=np.array([-.01,-.02,-.03]);p=m.network_prices(A,d)
        np.testing.assert_allclose(p,A.T@p+d)
        np.testing.assert_allclose(m.network_prices(np.zeros((3,3)),d),d)
        with self.assertRaises(ValueError):m.network_prices(np.eye(3),d)
    def test_source_integrity_and_crude_scope(self):
        r=m.SOURCE
        for row in json.loads((r/'sources.json').read_text()):
            if row['status'].startswith('verified'):
                self.assertEqual(len(row['sha256']),64)
                self.assertTrue(row['url'].startswith('https://'))
                if (r/row['file']).exists():
                    self.assertEqual(hashlib.sha256((r/row['file']).read_bytes()).hexdigest(),row['sha256'])
        for c in [156,842]:
            d=json.loads((r/f'un_oil_{c}.json').read_text())['data']
            self.assertEqual({x['flowCode'] for x in d},{'M','X'})
            self.assertTrue(all(x['cmdCode']=='2709' and x['partnerCode']==0 and x['period']=='2023' for x in d))
        self.assertTrue(json.loads((r/'un_oil_156.json').read_text())['data'][0]['isNetWgtEstimated'])

if __name__=='__main__':unittest.main()
