"""TicTacToe"""


def main():
    """main"""
    r1 = input().strip()
    r2 = input().strip()
    r3 = input().strip()

    a1, a2, a3 = r1[0], r1[1], r1[2]
    b1, b2, b3 = r2[0], r2[1], r2[2]
    c1, c2, c3 = r3[0], r3[1], r3[2]

    def win(ch):
        s = ch * 3
        if s in (
            r1, r2, r3,
            a1 + b1 + c1,
            a2 + b2 + c2,
            a3 + b3 + c3,
            a1 + b2 + c3,
            a3 + b2 + c1
        ):
            return True
        return False

    if win("O"):
        print("O WIN")
    elif win("X"):
        print("X WIN")
    else:
        print("DRAW")


main()
