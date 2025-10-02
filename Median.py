"""Median"""


def main():
    """main"""
    number = list(map(int, input().split(",")))
    number.sort()
    n = len(number)

    if n % 2 == 1:
        median = number[n // 2]
    else:
        t1 = number[n // 2 - 1]
        t2 = t1 + 1
        median = (t1 + t2) / 2

    print(f"{median:.2f}")
main()
