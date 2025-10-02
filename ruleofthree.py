"""ruleofthree"""

n = int(input())
BEST = 0
BEST_THING = 0
BEST_PRICE = 0
BEST_WEIGH = 0
for i in range(n):
    i += 0
    PRICE = float(input())
    WEIGH = float(input())
    BEST = WEIGH / PRICE

    if BEST_THING < BEST or (PRICE < BEST_PRICE and BEST == BEST_THING):
        BEST_THING = BEST
        BEST_PRICE = PRICE
        BEST_WEIGH = WEIGH
print(f"{BEST_PRICE:.2f} {BEST_WEIGH:.2f}")
