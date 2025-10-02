"""main"""

import math

def main():
    """main"""
    n = int(input())
    total = 0

    for _ in range(n):
        x, y = map(int, input().split())
        d = math.sqrt(x**2 + y**2)

        if d <= 2:
            total += 5
        elif d <= 4:
            total += 4
        elif d <= 6:
            total += 3
        elif d <= 8:
            total += 2
        elif d <= 10:
            total += 1
        else:
            total += 0

    print(total)

main()
