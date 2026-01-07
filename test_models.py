import unittest
import pandas as pd

class TestLuxuryPricePrediction(unittest.TestCase):
    
    def test_data_loading(self):
        df = pd.read_csv('data/ssense_products.csv')
        self.assertGreater(len(df), 0)
        self.assertIn('price_usd', df.columns)
    
    def test_no_negative_prices(self):
        df = pd.read_csv('data/ssense_products.csv')
        self.assertTrue((df['price_usd'] >= 0).all())

if __name__ == '__main__':
    unittest.main()

