"""Meteorite"""


def main():
    """main"""
    a = float(input())
    b = int(input())
    c = float(input())
    metro = 1
    shoot = 0

    while a >= c:
        shoot += metro
        metro = b * metro
        a /= b
    print(shoot)
main()
