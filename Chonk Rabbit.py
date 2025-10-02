"""Chonk Rabbit"""


def main():
    """main"""
    N = int(input())
    count = 0
    max_weigt = -1
    max_name = ""
    for _ in range(N):
        name, weight = input().split()
        weight = int(weight)
        if weight > 15:
            count += 1
        if weight > max_weigt:
            max_weigt = weight
            max_name = name
    print(count)
    print(f"{max_name} {max_weigt}")

main()
