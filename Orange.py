"""Orange"""


def main():
    """Orange"""
    L = int(input())
    sell = int(input())

    top = 1
    while top <= L:
        orange_top = top * top
        if sell >= orange_top:
            sell -= orange_top
            top += 1
        else:
            break
    print(L - top + 1)
main()
