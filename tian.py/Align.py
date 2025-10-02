'''Align'''
def main():
    '''Align'''
    size = int(input())
    rlc = input()
    text = input()

    spaces = size - len(text)

    if rlc == "left":
        left_spaces = 0
        right_spaces = spaces
    elif rlc == "right":
        left_spaces = spaces
        right_spaces = 0
    else:
        left_spaces = (spaces + 1) // 2
        right_spaces = spaces - left_spaces

    result = " " * left_spaces + text + " " * right_spaces
    print(result)

main()
