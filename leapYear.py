"""leep year"""

y = int(input())

if not y % 4 and (y % 100 or not y % 400):
    print(f"{y} is a leap year.")
else:
    print(f"{y} is not a leap year.")
