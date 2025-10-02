"""key"""


def main():
    """main"""
    id = input()
    card = list(map(int, id))
    x = sum(card)
    n = int(str(x[-3:]) * 10)

    key = x + n
    if key >= 1000:
        print(key)
    else:
        key = key + 1000

main()
