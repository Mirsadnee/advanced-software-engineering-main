from abc import ABC, abstractmethod


class PricingRule(ABC):
    """Contract for interchangeable course pricing strategies."""

    @abstractmethod
    def price(self, fee):
        raise NotImplementedError


class PercentageDiscount(PricingRule):
    """Calculates a fee after applying a percentage discount."""

    def __init__(self, percent):
        if not 0 <= percent <= 100:
            raise ValueError("Discount must be between 0 and 100 percent")
        self.percent = percent

    def price(self, fee):
        if fee < 0:
            raise ValueError("Fee must be nonnegative")
        return fee * (100 - self.percent) // 100
