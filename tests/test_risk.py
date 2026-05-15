import pytest

from risk import validate_order


def test_allows_exact_cash_fill():
    validate_order(quantity=10, price=5.0, cash_balance=50.0)


def test_rejects_insufficient_cash():
    with pytest.raises(ValueError, match="insufficient cash"):
        validate_order(quantity=10, price=5.0, cash_balance=49.99)


def test_rejects_non_positive_quantity():
    with pytest.raises(ValueError, match="quantity must be positive"):
        validate_order(quantity=0, price=5.0, cash_balance=100.0)
