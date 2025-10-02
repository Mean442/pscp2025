"""Sequence V"""


def main():
    """main"""
    n = int(input().strip())
    count = 0
    row = []
    for i in range(n, 0, -1):
        row.append(str(i))
        count += 1
        if count == 7:
            print(" ".join(row))
            row = []
            count = 0
    if row:
        print(" ".join(row))
main()
