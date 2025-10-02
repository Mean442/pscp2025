"""Sequence VI"""


def main():
    """main"""

    n = int(input().strip())

    for i in range(1, n + 1):
        row = []
        for j in range(1, i + 1):
            row.append(str(j))
        print(" ".join(row))

main()
