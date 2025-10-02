"""Backward"""


def main():
    """main"""
    my_list = []
    while True:
        text = input().strip()
        if text == "NULL":
            break
        my_list.append(text)

    print(* reversed(my_list), sep= "\n")

main()
