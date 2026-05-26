import unittest
from src.Customer import Customer
from src.CustomerType import CustomerType


class TestCustomer(unittest.TestCase):
    def setUp(self):
        self.customer = Customer("John Unittest", CustomerType.REGULAR)

    def test_customer_types(self):
        #REGULAR
        regular_customer = Customer("John Regular User", CustomerType.REGULAR)
        self.assertEqual(regular_customer.get_customer_type(), CustomerType.REGULAR)
        
        #PREMIUM  
        premium_customer = Customer("John Premium User", CustomerType.PREMIUM)
        self.assertEqual(premium_customer.get_customer_type(), CustomerType.PREMIUM)
        
        #VIP
        vip_customer = Customer("John VIP User", CustomerType.VIP)
        self.assertEqual(vip_customer.get_customer_type(), CustomerType.VIP)
        
        #Verify each class behaves correctly
        for customer_type in [CustomerType.REGULAR, CustomerType.PREMIUM, CustomerType.VIP]:
            test_customer = Customer(f"Test {customer_type.value}", customer_type)
            self.assertEqual(test_customer.get_customer_type(), customer_type)

    def test_class_invalid_customer_types(self):
        invalid_types = [
            ("string", "REGULAR"),            
            ("none", None),                   
            ("integer", 123),                
            ("float", 45.6),                 
            ("list", ["REGULAR"]),           
            ("dict", {"type": "REGULAR"}),   
            ("boolean", True),               
        ]
        
        for description, invalid_type in invalid_types:
            with self.subTest(invalid_type=description):
                with self.assertRaises(ValueError) as context:
                    Customer("Test User", invalid_type)
                self.assertIn("customer_type must be an instance of CustomerType", str(context.exception))

    def test_class_name_types(self):
        #Regular strings
        regular_names = ["Johnathan Wick", "Neo", "Le Bob"]
        for name in regular_names:
            customer = Customer(name, CustomerType.REGULAR)
            self.assertEqual(customer.get_name(), name)
        
        #Edge case strings
        edge_cases = ["", "A" * 1000, "  spaces  ", "123Numbers"]
        for name in edge_cases:
            customer = Customer(name, CustomerType.VIP)
            self.assertEqual(customer.get_name(), name)
        
        #None values
        none_customer = Customer(None, CustomerType.REGULAR)
        self.assertIsNone(none_customer.get_name())

    def test_name_lengths(self):
        #Minimum boundary: Empty string
        min_customer = Customer("", CustomerType.REGULAR)
        self.assertEqual(min_customer.get_name(), "")
        
        #Single character (boundary + 1)
        single_char_customer = Customer("A", CustomerType.PREMIUM)
        self.assertEqual(single_char_customer.get_name(), "A")
        

if __name__ == '__main__':
    unittest.main()
        
