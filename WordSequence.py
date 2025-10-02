"""WordSequence I"""


def main():
    """main"""

    s = input().strip()
    for i in range(1, len(s) + 1):
        print(s[:i])

main()
