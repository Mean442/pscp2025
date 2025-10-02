"""Coke"""

A = int(input())
B = int(input())
C = int(input())
D = int(input())

PRICE = 0
LID = 0
BOUGHT = 0

while BOUGHT < D:
    if 0 < B <= LID and C <= A:
        LID -= B
        PRICE += C
    else:
        PRICE += A
    LID += 1
    BOUGHT += 1

print(PRICE)
