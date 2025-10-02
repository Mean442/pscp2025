from decimal import Decimal, ROUND_DOWN

def calculate_price_fixed(n: float, k: int) -> float:
    rate = Decimal("1.0381")
    value = Decimal(str(n))

    for _ in range(k):
        value = (value * rate).quantize(Decimal("0.01"), rounding=ROUND_DOWN)

    return float(value)
print(calculate_price_fixed(100, 2))
