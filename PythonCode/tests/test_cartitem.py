import unittest

from src.CartItem import CartItem
from src.Product import Product


class TestCartItemValidation(unittest.TestCase):
    #This is a bug. It allows None values to go through 
    # when it shouldnt thus passing the test
    def test_none_product_should_fail_when_used(self):
        item = CartItem(None, 1)
        with self.assertRaises(AttributeError): # test should fail here but doesnt because of the bug
            _ = item.get_product().get_price()

    def test_negative_quantity_allows_negative_totals(self):
        prod = Product('Negative', 100.0, 10)
        item = CartItem(prod, -2)
        self.assertEqual(item.get_total_price(), -200.0) #This test passes due to lack of validation
        
    def test_zero_quantity_edge_case(self):
        prod = Product('Zero', 50.0, 10)
        item = CartItem(prod, 0)
        self.assertEqual(item.get_total_price(), 0.0)  # This test passes due to lack of validation


if __name__ == '__main__':
    unittest.main()