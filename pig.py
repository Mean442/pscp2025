"""Pig weights problem"""

def main():
    """Main"""
    n = int(input())
    weights = input().split()

    total = 0
    parts = ""
    i = 0

    while i < 2 * n:
        w1 = int(weights[i])
        w2 = int(weights[i + 1])

        bigger = w1
        if w2 > bigger:
            bigger = w2

        total += bigger

        if not parts:
            parts = str(bigger)
        else:
            parts = parts + " + " + str(bigger)

        i += 2

    if " + " in parts:
        print(parts + " = " + str(total))
    else:
        print(total)

main()
