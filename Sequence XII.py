"""Mirror Diamond Pattern"""

def main():
    n = int(input())
    size = 2 * n - 1
    center = n - 1
    for i in range(size):
        row = []
        for j in range(size):
            val = n - min(abs(i - center), abs(j - center))
            row.append(f"{val:02d}")
        print(" ".join(row))

main()
