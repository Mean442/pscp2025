"""main"""

def main():
    """main"""
    n = int(input())
    size = 2 * n - 1
    for i in range(size):
        row = []
        for j in range(size):
            val = n - abs(abs(i - (n - 1)) - abs(j - (n - 1)))
            row.append(f'{val:02d}')
        print(' '.join(row))
main()
