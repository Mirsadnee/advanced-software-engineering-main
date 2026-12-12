from pricing_rules import PercentageDiscount


def default_pricing_rules():
    """Returns the configured pricing rules for known plans."""
    return {
        "STANDARD": PercentageDiscount(0),
        "STUDENT": PercentageDiscount(10),
        "PROFESSOR": PercentageDiscount(20),
        "ALUMNI": PercentageDiscount(15),
        "STAFF": PercentageDiscount(25),
    }
