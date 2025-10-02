"""gcd"""

import math


N = int(input())
number = []

for i in range(N):
    num = int(input())
    number.append(num)

gcd_all = number[0]

for i in range(1, N):
    gcd_all = math.gcd(gcd_all, number[i])
print(gcd_all)
