"""main"""


def main():
    """main"""
    W, H = map(int, input().split())
    M, N = map(int, input().split())
    X = list(map(int, input().split()))
    Y = list(map(int, input().split()))


    assert len(X) == M
    assert len(Y) == N

    X = [0] + X + [W]
    Y = [0] + Y + [H]

    areas = []
    for i in range(len(X) - 1):
        width = X[i+1] - X[i]
        for j in range(len(Y) - 1):
            height = Y[j+1] - Y[j]
            areas.append(width * height)

    first = 0
    second = 0
    for a in areas:
        if a > first:
            second = first
            first = a
        elif a > second:
            second = a

    print(first)
    print(second)

main()
