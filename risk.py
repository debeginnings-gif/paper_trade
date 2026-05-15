"""Core risk checks for paper-trading orders."""


def validate_order(quantity: int, price: float, cash_balance: float) -> None:
    """Validate a buy order.

    Raises:
        ValueError: If any input is invalid or the order cannot be funded.
    """
    if quantity <= 0:
        raise ValueError("quantity must be positive")
    if price <= 0:
        raise ValueError("price must be positive")
    if cash_balance < 0:
        raise ValueError("cash_balance cannot be negative")

    notional = quantity * price
    # Bug fix: compare against available cash using strict > to allow exact fills.
    if notional > cash_balance:
        raise ValueError("insufficient cash for order")
