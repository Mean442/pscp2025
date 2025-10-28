"""Diabete"""
import json

def main():
    """Diabete"""
    exceed = 0
    non_ceed = 0

    data = json.loads(input())

    for i in data:
        name = i["name"]
        age = int(i["age"])
        sugar = i["sugar"]

        if 6 <= age <= 13:
            limit = 16
        elif 14 <= age < 25:
            limit = 24
        elif 25 <= age < 60:
            limit = 16
        elif age >= 60:
            limit = 16
        else:
            print(f"{name} ({age}): error")
            continue
        # chek limit
        if sugar > limit:
            print(f"{name} ({age}): eat too much sugar")
            exceed += 1
        else:
            print(f"{name} ({age}): eat sugar within the limit")
            non_ceed += 1

    print() #โห่พี่ ทำกันเกินไป
    print(f"Exceed: {exceed}")
    print(f"Not Exceed: {non_ceed}")
main()
