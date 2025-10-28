'''weight'''
def checkfull(full, fat):
    '''checkfull'''
    diff = full / 2
    if abs(full - fat) > diff:
        return 1
    return 0

def weight():
    '''weight'''
    full = float(input())
    p1 = float(input())
    p2 = float(input())
    p3 = float(input())
    p4 = full * 4 - (p1 + p2 + p3)
    if full > 15000 or (p1 + p2 + p3 + p4) > 15000:
        print("Overweight")
        return
    if (checkfull(full, p1) or checkfull(full, p2) or checkfull(full, p3)) or checkfull(full, p4):
        print("Unbalance")
        return
    print(f"Pass {p4:.2f}")
weight()
