""""Sequence VII"""

def main():
    """main"""
    n = int(input().strip())

    # up
    for i in range(1, n+1):
        row = []
        for j in range(1, i+1):
            row.append(str(j))
        print(" ".join(row))

    # down
    for i in range(n-1, 0, -1):
        row = []
        for j in range(1, i+1):
            row.append(str(j))
        print(" ".join(row))


main()
