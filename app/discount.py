"""Расчёт итоговой суммы заказа со скидкой."""
import os

DISCOUNT_RATE = 0.05
DISCOUNT_THRESHOLD = 5000


def final_price(amount: int) -> int:
    """Вернуть сумму заказа со скидкой.

    При amount <= 0 бросает ValueError.
    При amount >= 5000 применяет скидку 5 %, иначе скидку не применяет.
    Результат округляется вниз до целого рубля.
    """
    if amount <= 0:
        raise ValueError("Сумма заказа должна быть положительной")
    if amount >= DISCOUNT_THRESHOLD:
        return int(amount * (1 - DISCOUNT_RATE))
    return amount
