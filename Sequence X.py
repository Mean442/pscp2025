"""Sequence X"""


def main():
    """main"""
    n = int(input().strip())

   #up
    for i in range(1, n+1):
        row = []
        for j in range(1, i+1):
            row.append(f"{j:02}")
        for j in range(i-1, 0, -1):
            row.append(f"{j:02}")
        spaces = "   " * (n - i)
        print(spaces + " ".join(row))

    #down
    for i in range(n-1, 0, -1):
        row = []
        for j in range(1, i+1):
            row.append(f"{j:02}")
        for j in range(i-1, 0, -1):
            row.append(f"{j:02}")
        spaces = "   " * (n - i)
        print(spaces + " ".join(row))

main()
