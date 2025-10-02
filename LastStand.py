"""LastStand"""
import json

def main():
    """main"""
    data = json.loads(input())

    x = []

    for i in data:
        last_digit = str(i)[-1]
        # last_digit = i % 10
        x.append(last_digit)

    for item in x:
        print(item)
main()
