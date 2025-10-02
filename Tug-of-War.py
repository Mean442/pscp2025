"""Tug-of-War"""

TEAMA = 0
TEAMB = 0

for i in range(20):
    power = int(input())
    if i < 10:
        TEAMA += power
    else:
        TEAMB += power

if TEAMA > TEAMB:
    print("B")
elif TEAMB > TEAMA:
    print("A")
else:
    print("AB")
