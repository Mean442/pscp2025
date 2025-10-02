"""PickThemAgain"""

def main():
    """main"""
    number = map(int, input().split())

    x = []

    for i in number:
        if not i % 3 or not i % 5:
            x.append(i)

    if len(x) > 0:
        for i in x[::-1]:
            y = str(i)
            print(y)
    else :
        print("Nope")

main()
