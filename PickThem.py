"""PickThem"""
import json
def main():
    """main"""

    data = json.loads(input())
    my_list = []

    for i in data:
        if not i % 2:
            my_list.append(i)

    if len(my_list) > 0:
        for i in my_list:
            print(i)
    else:
        print("Nope")
main()
