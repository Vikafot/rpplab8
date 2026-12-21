"""Тесты функции final_price."""

import pytest

from app.discount import final_price


def test_no_discount():
    assert final_price(1000) == 1000


def test_just_below_threshold():
    assert final_price(4999) == 4999


def test_discount_at_threshold():
    assert final_price(5000) == 4750


@pytest.mark.parametrize("amount", [0, -1])
def test_non_positive_raises_value_error(amount):
    with pytest.raises(ValueError):
        final_price(amount)
