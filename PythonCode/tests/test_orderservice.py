import unittest
from unittest.mock import Mock

from src.Customer import Customer
from src.CustomerType import CustomerType
from src.Product import Product
from src.CartItem import CartItem
from src.ShoppingCart import ShoppingCart
from src.DiscountService import DiscountService
from src.OrderService import OrderService
from src.PaymentService import PaymentService
from src.InventoryService import InventoryService


class TestOrderServiceBugs(unittest.TestCase):

    def setUp(self):
        self.discount_service = DiscountService()
        self.customer_vip = Customer("VIP UnitTest", CustomerType.VIP)
    # This test exposes a bug in OrderService where it charges the pre-discount price
    # It passes when it should fail
    def test_order_charges_pre_discount_price(self):
       
        cart = ShoppingCart(self.customer_vip, self.discount_service)
        
        # Add high-value item to trigger tier discount
        cart.add_item(CartItem(Product("Expensive", 10000.0, 5), 1))
        
        # Calculate expected prices
        total_before_discount = cart.calculate_total()  # 10000
        total_after_discount = cart.calculate_final_price()  # Should be less
        
        # Verify discount is applied
        self.assertLess(total_after_discount, total_before_discount,
                       msg="Final price should be less than pre-discount total")
        
        # Mock services
        mock_payment = Mock(spec=PaymentService)
        mock_payment.process_payment.return_value = True
        mock_inventory = Mock(spec=InventoryService)
        
        order_service = OrderService(mock_payment, mock_inventory)
        
        # Place order
        result = order_service.place_order(cart, "1234567890123456")
        
        # OrderService charges the full price (10000) instead of discounted price
        mock_payment.process_payment.assert_called_once()
        actual_charged_amount = mock_payment.process_payment.call_args[0][1]
        
        # This assertion will PASS 
        self.assertEqual(actual_charged_amount, total_before_discount,
                        msg=(" OrderService charges pre-discount price"))


if __name__ == '__main__':
    unittest.main()
        
       
    