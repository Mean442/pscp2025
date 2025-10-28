"""Lotto"""
def main():
    """Lotto"""
    r1 = input()
    r2 = input()
    r3 = input()
    r4 = input()
    r5 = input()
    r6 = input()
    buy = input()

    x = 0
    k1 = int(r1) - 1
    k2 = int(r1) + 1
    if len(str(k1)) < 6:
        b = 6 - len(str(k1))
        k1 = "0" * b + str(k1)
    if len(str(k2)) < 6:
        b = 6 - len(str(k2))
        k2 = "0" * b + str(k2)
    if r1 == "999999":
        k2 = "000000"
    if r1 == "000000":
        k1 = 999999
    if buy == str(k1) or buy == str(k2):
        x += 100000
    if buy == r1:
        x += 6000000
    if buy[4:] == r2:
        x += 2000
    if buy[:3] == r3:
        x += 4000
    if buy[:3] == r4:
        x += 4000
    if buy[3:] == r5:
        x += 4000
    if buy[3:] == r6:
        x += 4000
    print(x)
main()
