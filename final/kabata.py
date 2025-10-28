"""kabata"""
def main():
    """main"""
    cost = int(input())
    for _ in range(cost):
        text = input()
        ka = text.count("ka") * 2
        ba = text.count("ba") * 2
        ta = text.count("ta") * 2
        bak = text.count("bakka")
        count = ka + ba + ta + bak
        if text.count("baka") > 0:
            print("no")
        elif count == len(text):
            print("yes")
        else:
            print("no")
main()
