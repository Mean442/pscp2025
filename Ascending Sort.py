"""Ascending Sort"""


n = int(input())
number = []

for i in range(n):
    i += 0
    num = int(input())
    number.append(num)

number.sort()

for num in number:
    print(num)
