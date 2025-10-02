"""Sequence III"""


def main():
    """main"""

    n = int(input().strip())

    for i in range(1, n + 1):
        # row = []
        for j in range(1, n + 1):
            print(i + j, end=(" " if j < n else "\n"))

main()
