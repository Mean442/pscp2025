"""Divide3Or5"""


n = int(input())
SUM1 = 0

for i in range(1, n + 1):
    if not i % 3 or not i % 5:
        SUM1 += i

print(SUM1)
#อ่านโจทย์ดีๆ
