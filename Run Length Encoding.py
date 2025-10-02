"""Run Length Encoding"""


def main():
    """main"""
    text = input().strip()

    x = text[0]
    count = 1

    for i in range(1, len(text)):
        if text[i] == x:
            count += 1
        else:
            print(str(count) + x, end="")
            x = text[i]
            count = 1

    print(str(count) + x)

main()
