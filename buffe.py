"""Buffe"""

x = int(input())
y = int(input())
a = int(input())
z = int(input())


g = z // x
l = z % x

total = (g * y + l) * a

print(total)
