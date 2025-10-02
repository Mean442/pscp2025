"""3nPlus1"""

def main():
    """main"""
    while True:
        n = int(input())
        if not n:
            break

        count = 1
        while n != 1:
            if not n % 2:
                n = n // 2
            else:
                n = 3 * n + 1
            count += 1

        print(count)
main()
