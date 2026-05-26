import unittest
from unittest.mock import Mock

from src.Customer import Customer
from src.CustomerType import CustomerType
from src.Product import Product
from src.CartItem import CartItem
from src.ShoppingCart import ShoppingCart
from src.DiscountService import DiscountService
from src.InventoryService import InventoryService
from src.PaymentService import PaymentService


class TestSystemRequirementsE2E(unittest.TestCase):
    def setUp(self):
        self.discount_service = DiscountService()
        self.customer_regular = Customer("Jonathon Wickathon", CustomerType.REGULAR)
        self.customer_premium = Customer("Darth Unittest", CustomerType.PREMIUM)
        self.customer_vip = Customer("IDK", CustomerType.VIP)

        self.laptop = Product("Laptop", 1000.0, 100)
        self.mouse = Product("Mouse", 50.0, 100)
        self.keyboard = Product("Keyboard", 100.0, 100)

    def test_cart_add_remove_and_totals(self):
        cart = ShoppingCart(self.customer_regular, self.discount_service)
        cart.add_item(CartItem(self.laptop, 2))     # 2000
        cart.add_item(CartItem(self.mouse, 3))      # 150
        self.assertEqual(cart.calculate_total(), 2150.0)

        items = cart.get_items()
        cart.remove_item(items[1])
        self.assertEqual(cart.calculate_total(), 2000.0)

    def test_tiered_discounts_boundaries(self):
        cart_below = ShoppingCart(self.customer_regular, self.discount_service)
        cart_below.add_item(CartItem(Product("P1", 999.0, 10), 1))
        self.assertAlmostEqual(cart_below.calculate_final_price(), 999.0, places=2)

        cart_at = ShoppingCart(self.customer_regular, self.discount_service)
        cart_at.add_item(CartItem(Product("P2", 1000.0, 10), 1))
        self.assertAlmostEqual(cart_at.calculate_final_price(), 1000.0, places=2)

        cart_above = ShoppingCart(self.customer_regular, self.discount_service)
        cart_above.add_item(CartItem(Product("P3", 1001.0, 10), 1))
        self.assertAlmostEqual(cart_above.calculate_final_price(), 1001.0 * 0.85, places=2)

    def test_customer_type_discounts_stack(self):
        base = Product("Base", 2000.0, 10)
        def final_for(ct):
            cart = ShoppingCart(Customer("X", ct), self.discount_service)
            cart.add_item(CartItem(base, 1))
            return cart.calculate_final_price()
        reg = final_for(CustomerType.REGULAR)   # 2000 * 0.85
        pre = final_for(CustomerType.PREMIUM)   # +20%
        vip = final_for(CustomerType.VIP)       # +15%
        self.assertLess(pre, vip)  # Premium gets bigger discount than VIP
        self.assertLess(vip, reg)  # VIP gets bigger discount than Regular

    @unittest.expectedFailure
    def test_bundle_discount_laptop_mouse(self):
        cart = ShoppingCart(self.customer_regular, self.discount_service)
        cart.add_item(CartItem(self.laptop, 1))   # 1000
        cart.add_item(CartItem(self.mouse, 1))    # 50
        expected_after_bundle = 1000.0 + (50.0 * 0.90)  # 1045.0
        expected_final = expected_after_bundle * 0.85   # 888.25
        self.assertAlmostEqual(cart.calculate_final_price(), expected_final, places=2)

    @unittest.expectedFailure
    def test_coupon_codes(self):
        cart1 = ShoppingCart(self.customer_regular, self.discount_service)
        cart1.add_item(CartItem(self.laptop, 1))
        cart1.apply_coupon_code("DISCOUNT10")
        self.assertAlmostEqual(cart1.calculate_final_price(), 1000.0 * 0.90, places=2)

    def test_coupon_codes_2(self):
        cart2 = ShoppingCart(self.customer_regular, self.discount_service)
        cart2.add_item(CartItem(Product("Big", 8000.0, 5), 1))  # tier 20%
        cart2.apply_coupon_code("SAVE50")
        self.assertAlmostEqual(cart2.calculate_final_price(), 6360.0, places=2)

    def test_tiered_discounts_with_customer_types(self):
        # Test each tier with different customer types
        # Tier 2 (20%) + Premium (20%) = 40% total
        cart_premium_tier2 = ShoppingCart(self.customer_premium, self.discount_service)
        cart_premium_tier2.add_item(CartItem(Product("PremTier2", 8000.0, 10), 1))
        self.assertAlmostEqual(cart_premium_tier2.calculate_final_price(), 8000.0 * 0.60, places=2)
    
        # Tier 3 (25%) + VIP (15%) = 40% total
        cart_vip_tier3 = ShoppingCart(self.customer_vip, self.discount_service)
        cart_vip_tier3.add_item(CartItem(Product("VIPTier3", 16000.0, 10), 1))
        self.assertAlmostEqual(cart_vip_tier3.calculate_final_price(), 16000.0 * 0.60, places=2)
    
        # Tier 3 (25%) + Premium (20%) = 45% total
        cart_premium_tier3 = ShoppingCart(self.customer_premium, self.discount_service)
        cart_premium_tier3.add_item(CartItem(Product("PremTier3", 20000.0, 10), 1))
        self.assertAlmostEqual(cart_premium_tier3.calculate_final_price(), 20000.0 * 0.55, places=2)
    
    @unittest.expectedFailure
    def test_discount_order_all_types_stacking(self):
            # Multiple laptops and mice to test bundle on all pairs
            cart = ShoppingCart(self.customer_premium, self.discount_service)
            cart.add_item(CartItem(Product("Laptop", 5000.0, 10), 2))  # 10000
            cart.add_item(CartItem(Product("Mouse", 200.0, 10), 2))    # 400
            cart.apply_coupon_code("SAVE50")
            cart.set_promotion_active(True)
            expected = 10310.0 * 0.35
            self.assertAlmostEqual(cart.calculate_final_price(), expected, places=2)

    def test_receipt_shows_all_items_and_prices(self):
    
        import io
        import sys
        
        cart = ShoppingCart(self.customer_regular, self.discount_service)
        cart.add_item(CartItem(self.laptop, 2))
        cart.add_item(CartItem(self.mouse, 3))
        
        captured_output = io.StringIO()
        sys.stdout = captured_output
        cart.print_receipt()
        sys.stdout = sys.__stdout__
        
        receipt = captured_output.getvalue()
        
        # Verify required elements per Requirement #9
        self.assertIn("Laptop", receipt, msg="Receipt must show item names")
        self.assertIn("Mouse", receipt, msg="Receipt must show item names")
        self.assertIn("2 x", receipt, msg="Receipt must show quantities")
        self.assertIn("3 x", receipt, msg="Receipt must show quantities")
        self.assertIn("1000", receipt, msg="Receipt must show unit prices")
        self.assertIn("50", receipt, msg="Receipt must show unit prices")
        self.assertIn("Total before discount", receipt, msg="Receipt must show total before discounts")
        self.assertIn("Final price after discounts", receipt, msg="Receipt must show final price")
        self.assertIn("2150", receipt, msg="Receipt must show correct subtotal")
        
    def test_promotion_overrides_all(self):
        cart = ShoppingCart(self.customer_premium, self.discount_service)
        cart.add_item(CartItem(Product("Big", 8000.0, 5), 1))
        cart.apply_coupon_code("DISCOUNT10")
        cart.set_promotion_active(True)
        # Final price should be exactly 25% off total, ignoring other discounts
        self.assertAlmostEqual(cart.calculate_final_price(), 8000.0 * 0.75, places=2)

    def test_inventory_updates_stock_or_errors(self):
        inv = InventoryService()
        p_ok = Product("Stocked", 10.0, 3)
        inv.update_stock(CartItem(p_ok, 2))
        self.assertEqual(p_ok.get_stock(), 1)
        p_bad = Product("Low", 10.0, 1)
        with self.assertRaises(RuntimeError):
            inv.update_stock(CartItem(p_bad, 5))

    def test_payment_success_path(self):
        svc = PaymentService()
        self.assertTrue(svc.process_payment("1234567890123456", 99.99))
    
    @unittest.expectedFailure
    def test_payment_invalid_card_number(self):
        payment_service = PaymentService()
        
        # Test various invalid card lengths
        invalid_cards = [
            "123",                    
            "12345678901234",         
            "123456789012345",        
            "12345678901234567",      
            "123456789012345678901",  
            "",                    
            "abcd1234567890ab",       
        ]
        
        for invalid_card in invalid_cards:
            with self.subTest(card=invalid_card):
                with self.assertRaises(Exception, msg=f"Card {invalid_card} should raise exception"):
                    payment_service.process_payment(invalid_card, 100.0)


    def test_order_flow_with_mocks(self):
        inv = Mock(spec=InventoryService)
        pay = Mock(spec=PaymentService)
        pay.process_payment.return_value = True

        cart = ShoppingCart(self.customer_regular, self.discount_service)
        cart.add_item(CartItem(self.keyboard, 2))  # 200

        for item in cart.get_items():
            inv.update_stock(item)
        total = cart.calculate_total()
        ok = pay.process_payment("1234567890123456", total)

        inv.update_stock.assert_called_once()
        pay.process_payment.assert_called_once_with("1234567890123456", 200.0)
        self.assertTrue(ok)


if __name__ == '__main__':
    unittest.main()
