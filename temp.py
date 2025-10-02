"""Temp"""

temp = float(input())
from_C = input().strip().upper()
to_other = input().strip().upper()

if from_C == "C":
    c = temp
elif from_C == "K":
    c = temp - 273.15
elif from_C == "F":
    c = (temp - 32) * 5 / 9
elif from_C == "R":
    c = (temp - 491.67) * 5/9
else :
    raise ValueError("Error")

if to_other == "C":
    result = c
elif to_other == "K":
    result = c + 273.15
elif to_other == "F":
    result = c * 9/5 + 32
elif to_other == "R":
    result = (c + 273.15) * 9/5
else :
    raise ValueError("Error")

print(f"{result:.2f}")
