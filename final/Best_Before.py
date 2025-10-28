"""Best_Before"""


def main():
    """main"""
    n = int(input())
    result = "no clue"

    for _ in range(n):
        num = input().strip()
        d = int(num[:2])
        m = int(num[2:4])

        if 1 <= d <= 31 and 13 <= m <= 31:
            result = "ddmmyy"
            break
        elif 13 <= d <= 31 and 1 <= m <= 12:
            result = "mmddyy"
            break
        else:
            continue

    print(result)

main()
