"""Sequence I"""


def main():
    """main"""
    m = int(input())
    n = int(input())

    count = 1
    for _ in range(m):
        for col in range(n):
            if col < n - 1:
                print(count, end=' ')
            else:
                print(count, end='')
            count += 1
        print()

main()
