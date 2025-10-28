"""paper"""


def main():
    """paper"""

    x = input().strip()
    y = input().strip()

    dx = int(x[1:])
    dy = int(y[1:])

    d = dy - dx

    ans = 2 ** d
    print(ans)
main()
