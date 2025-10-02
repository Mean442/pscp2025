"""Grocery"""


def main():
    """mian"""
    c, k, m = input().split()
    c = int(c)
    k = int(k)
    m = int(m)

    x = 10
    y = 25
    mm = 3

    total = (c * x) + (k * y) + (m * mm)
    print(total)

main()
