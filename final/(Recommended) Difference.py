"""(Recommended) Difference"""


def main():
    """main"""

    n = int(input())
    m = int(input())

    A = set()
    for _ in range(n):
        A.add(int(input()))

    B = set()
    for _ in range(m):
        B.add(int(input()))


    x = sorted(A - B)

    for i in x:
        print(i, end=" ")



main()
