'''Donut'''
import math
def main():
    '''Donut'''
    a = int(input())
    b = int(input())
    c = int(input())
    d = int(input())

    n = math.ceil(d / (b + c))

    cost = n * b * a
    total = n * (b + c)
    print(cost, total)
main()
