"""MissingNumber"""


def main():
    """main"""
    n = int(input())
    number = []
    while True:
        x = int(input())
        if not x:
            break
        number.append(x)

    miss = []
    for i in range(1, n + 1):
        if i not in number:
            miss.append(i)
            print(i)

main()
