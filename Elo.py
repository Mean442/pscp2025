"""elo"""

RA = float(input())
RB = float(input())
STR1 = str(input())

EA = 1 / (1 + 10 ** ((RB - RA) / 400))

EB = 1 / (1 + 10 ** ((RA - RB) / 400))

if STR1 == "A":
    print(f"{EA:.2f}")
else :
    print(f"{EB:.2f}")
