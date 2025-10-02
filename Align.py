"""Align"""


def main():
    """main"""
    witch = int(input().strip())
    mode = str(input().lower())
    text = input()

    legth = len(text)
    space = witch - legth

    if mode == "left":
        left = 0
        right = space
    elif mode == "right":
        left = space
        right = 0
    elif mode == "center":
        left = (space + 1) // 2
        right = space - left
    else:
        left = 0
        right = space

    result = " " * left + text + " " * right
    print(result)

main()
