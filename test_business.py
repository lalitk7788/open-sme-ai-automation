import unittest
from business import quotation, manufacturing_cost, low_stock
class BusinessTests(unittest.TestCase):
    def test_quote(self): self.assertEqual(quotation(4,3400)['total'],'16048.00')
    def test_discount(self): self.assertEqual(quotation(2,100,10)['total'],'212.40')
    def test_invalid(self):
        with self.assertRaises(ValueError): quotation(-1,100)
    def test_cost(self): self.assertEqual(manufacturing_cost(100,50,50,2)['per_unit'],'100.00')
    def test_stock(self): self.assertEqual(len(low_stock([{'stock':2,'reorder_level':3},{'stock':5,'reorder_level':3}])),1)
if __name__=='__main__': unittest.main()
