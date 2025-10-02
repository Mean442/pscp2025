"""Meteorite"""
def main():
    """Meteorite"""
    a = float(input())
    b = int(input())
    c = float(input())
    meteo = 1
    count = 0

    while a >= c:
        count += meteo
        meteo = b * meteo
        a /= b
    print(count)
main()
