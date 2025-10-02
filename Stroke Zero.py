"""stoke zero"""


def main():
    """main"""
    N = int(input().strip())

    for i in range(1, N +1):
        row = []
        for j in range(1, i + 1):
            if i == N:
                row.append("0")
            elif j in (1, i):
                row.append("0")
            else:
                row.append("1")
        print(" ".join(row))


main()
