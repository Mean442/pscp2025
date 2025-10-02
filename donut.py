"""Donut problem - optimized"""

def main():
    """main"""
    a = int(input())
    b = int(input())
    c = int(input())
    d = int(input())


    k1 = (d + (b+c) - 1) // (b+c)
    cost1 = k1 * b * a
    donuts1 = k1 * (b + c)


    k2 = d // (b+c)
    donuts2 = k2 * (b + c)
    cost2 = k2 * b * a
    if donuts2 < d:
        extra = d - donuts2
        cost2 += extra * a
        donuts2 += extra


    if cost1 < cost2 or (cost1 == cost2 and donuts1 > donuts2):
        print(cost1, donuts1)
    else:
        print(cost2, donuts2)

main()
