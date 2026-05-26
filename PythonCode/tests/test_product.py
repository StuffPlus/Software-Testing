import unittest
from src.Product import Product


class TestProduct(unittest.TestCase):

    def setUp(self):
        self.product = Product("Laptop", 1000.0, 10)
    
    def test_maximum_practical_values(self):
        max_product = Product("Max Product", 999999.99, 1000000)
        
        self.assertEqual(max_product.get_name(), "Max Product")
        self.assertEqual(max_product.get_price(), 999999.99)
        self.assertEqual(max_product.get_stock(), 1000000)
        
        # Test boundary operations
        max_product.reduce_stock(1000000)  # Reduce to exactly 0
        self.assertEqual(max_product.get_stock(), 0)
    
    
    def test_stock_transitions(self):
        transition_product = Product("Transition", 5.0, 2)
        
        # Positive to zero boundary
        transition_product.reduce_stock(2)
        self.assertEqual(transition_product.get_stock(), 0)
        
        # Set to negative (crossing zero boundary)
        transition_product.set_stock(-1)
        self.assertEqual(transition_product.get_stock(), -1)
        
        # Try to reduce from negative (should fail)
        with self.assertRaises(ValueError):
            transition_product.reduce_stock(1)
    

    def test_stock_reduction_classes(self):
        test_product = Product("EC Test", 10.0, 10)
        
   
        # Test class: 0 
        test_product.reduce_stock(0)
        self.assertEqual(test_product.get_stock(), 10)
        
        # Test class: 1 
        test_product.reduce_stock(1)
        self.assertEqual(test_product.get_stock(), 9)
        
        # Reset for boundary test
        test_product.set_stock(10)
        
        # Test class: available_stock
        test_product.reduce_stock(10)
        self.assertEqual(test_product.get_stock(), 0)
        
        # Reset for invalid class test
        test_product.set_stock(10)
        
        # Invalid class: > available_stock
        with self.assertRaises(ValueError):
            test_product.reduce_stock(11)
            
        # Test reducing from zero stock 
        test_product.set_stock(0)
        with self.assertRaises(ValueError):
            test_product.reduce_stock(1)
    
    def test_set_stock_classes(self):
        test_product = Product("Set Stock EC", 5.0, 5)
        
        # Valid classes: negative, zero, positive
        test_product.set_stock(-1)
        self.assertEqual(test_product.get_stock(), -1)
        
        test_product.set_stock(0)
        self.assertEqual(test_product.get_stock(), 0)
        
    
        test_product.set_stock(1)
        self.assertEqual(test_product.get_stock(), 1)
        
        # Test that negative stock prevents positive reductions
        test_product.set_stock(-5)
        with self.assertRaises(ValueError):
            test_product.reduce_stock(1)
        self.assertEqual(test_product.get_stock(), -5)

    def test_reduce_stock_error_message_content(self):
        with self.assertRaises(ValueError) as context:
            self.product.reduce_stock(15)
        
        error_message = str(context.exception)
        self.assertIn("Not enough stock available", error_message)
        
    def test_reduce_stock_error_preserves_state(self):
        original_stock = self.product.get_stock()
        original_name = self.product.get_name()
        original_price = self.product.get_price()
        
        try:
            self.product.reduce_stock(100)
        except ValueError:
            pass
        
        # Verify nothing changed
        self.assertEqual(self.product.get_stock(), original_stock)
        self.assertEqual(self.product.get_name(), original_name)
        self.assertEqual(self.product.get_price(), original_price)


if __name__ == '__main__':
    unittest.main()