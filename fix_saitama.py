"""Saitama training problem"""

def ceil_div(a, b):
    """integer ceil division"""
    return (a + b - 1) // b

def cal_days(p, s, j, r, pd, sd, jd, rd):
    """calculate minimum days required"""
    day_p = ceil_div(p, pd)
    day_s = ceil_div(s, sd)
    day_j = ceil_div(j, jd)
    day_r = ceil_div(r, rd)

    # หา maximum เองแบบทีละขั้น
    result = day_p
    if day_s > result:
        result = day_s
    if day_j > result:
        result = day_j
    if day_r > result:
        result = day_r

    return result

def main():
    p = int(input())
    s = int(input())
    j = int(input())
    r = int(input())
    pd = int(input())
    sd = int(input())
    jd = int(input())
    rd = int(input())

    print(cal_days(p, s, j, r, pd, sd, jd, rd))

main()
