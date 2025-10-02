"""ยีราฟ"""

def main():
    """main"""
    n = int(input())
    buildings = [int(input()) for _ in range(n)]
    peak_count = 0

    for i in range(n):
        left = buildings[i - 1] if i > 0 else -1
        right = buildings[i + 1] if i < n - 1 else -1

        if buildings[i] > left and buildings[i] > right:
            peak_count += 1

    print(peak_count)

main()
