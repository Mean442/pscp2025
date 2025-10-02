"""saitama"""

import math

def cal_days(p, s, j, r, pd, sd, jd, rd):
    """cal_day"""
    day_p = math.ceil(p / pd)
    day_s = math.ceil(s / sd)
    day_j = math.ceil(j / jd)
    day_r = math.ceil(r / rd)

    result = day_p
    if day_s > result:
        result = day_s
    if day_j > result:
        result = day_j
    if day_r > result:
        result = day_r
    return result

push = int(input())
sit = int(input())
jump = int(input())
run = int(input())
push_d = int(input())
sit_d = int(input())
jump_d = int(input())
run_d = int(input())


print(cal_days(push, sit, jump, run, push_d, sit_d, run_d, jump_d))
