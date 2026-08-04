"""A deliberately small module for PR review practice."""


def calculate_total(unit_price: float, quantity: int, discount_percent: float = 0) -> float:
    """Return the discounted order total.

    The starter version intentionally lacks input validation. Choose the input-validation
    task in README.md to improve it in your pull request.
    """
    subtotal = unit_price * quantity
    return round(subtotal * (1 - discount_percent / 100), 2)
