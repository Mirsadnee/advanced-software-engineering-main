from pricing_catalog import default_pricing_rules
from pricing_rules import PercentageDiscount


class PricingService:
    def __init__(self, rules=None, default_rule=None):
        self.rules = default_pricing_rules()
        if rules:
            self.rules.update(rules)
        self.default_rule = (
            default_rule if default_rule is not None else PercentageDiscount(0)
        )

    def register(self, plan, rule):
        self.rules[plan] = rule

    def price(self, plan, fee):
        rule = self.rules.get(plan, self.default_rule)
        return rule.price(fee)
