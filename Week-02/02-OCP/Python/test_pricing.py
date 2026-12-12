import unittest
from pricing_service import PricingService
from pricing_rules import PercentageDiscount


class PricingTest(unittest.TestCase):
    def test_plans(self):
        pricing = PricingService()
        cases = [
            ("STANDARD", 10000, 10000),
            ("STUDENT", 10000, 9000),
            ("PROFESSOR", 10000, 8000),
            ("ALUMNI", 10000, 8500),
            ("OTHER", 10000, 10000),
            ("STUDENT", 10001, 9000),
            ("STAFF", 10000, 7500),
            ("STAFF", 12345, 9258),
        ]
        for plan, fee, expected in cases:
            with self.subTest(plan=plan, fee=fee):
                self.assertEqual(pricing.price(plan, fee), expected)

    def test_new_plan_can_be_registered_without_changing_pricing_service(self):
        pricing = PricingService()
        pricing.register("CUSTOM", PercentageDiscount(5))

        self.assertEqual(pricing.price("CUSTOM", 10001), 9500)
