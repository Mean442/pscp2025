"""CALculator"""

N = int(input())
CAL = 0

for i in range(1, N + 1):
    if N == 1:
        CAL =+ 1
        break
    CAL += len(str(i))

if CAL == 1:
    print("1")
else:
    print(N + CAL)
