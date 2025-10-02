"""key"""


def main():
    """main"""
    idcard = input().strip()
    total = sum(map(int, idcard))
    key = total + int(idcard[-3:]) * 10

    if key < 1000:
        key += 1000
    print(str(key)[-4:])

main()
