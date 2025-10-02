""""Sequence IV"""


def main():
    """main"""
    n = int(input().strip())
    num = 1
    for _ in range(n):
        row = []
        for _ in range(n):
            row.append(str(num))
            num += 1
        print(" ".join(row))

main()
