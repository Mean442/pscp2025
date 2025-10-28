"""rule of three"""


def main():
    """main"""
    n = int(input())

    my_list = []
    for _ in range(n):
        price = float(input())
        w = float(input())
        best = w / price
        my_list.append((best, price, w))

    best = max(my_list, key=lambda x: (x[0], -x[1]))
    best_price = best[1]
    best_w = best[2]
    # print(my_list)
    # print(best)
    print(f"{best_price:.2f} {best_w:.2f}")

    
main()
