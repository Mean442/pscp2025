"""IT Business"""


def main():
    """Main"""
    accout = float(input())
    cash = float(input())
    state = 0

    while True:
        a = input().strip()

        if a == "end":
            break

        action = a[0]
        amout = float(a[2:])

        if action == "D":
            if cash >= amout:
                cash -= amout
                accout += amout
                state = 0
            else:
                state += 1
        elif action == "W":
            if accout >= amout:
                accout -= amout
                cash += amout
                state = 0
            else:
                state += 1

        if state == 3:
            break

    print(f"{accout:.2f}")
    print(f"{cash:.2f}")
main()
