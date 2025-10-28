"""(Recommended) CoinChangev1"""


def main():
    """main"""
    cost = int(input())
    total_coin = 0

    for i in [25, 10, 5, 1]:
        total_coin += cost // i
        cost = cost % i

    print(total_coin)


main()
