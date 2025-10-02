"""mian"""

def main():
    """main"""
    n = int(input())
    size = 2 * n - 1

    for i in range(size):
        row = []
        for j in range(size):
            layer = min(i, j, size - 1 - i, size - 1 - j)
            row.append(f"{layer+1:02d}")
        print(" ".join(row))

main()
