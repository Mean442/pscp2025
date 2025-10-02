"""Cyan's password generator"""


def main():
    """main"""
    name = input().strip()
    last_name = input().strip()
    age = input().strip()

    # length = len(name) + len(last_name)
    # if length >= 5:
    #     key = name[0:2] + last_name[-1] + age[-1]
    # elif len(name) < 5 or len(last_name):
    #     key = name[0] + age + last_name[-1]
    # else:
    #     key = name[0] + age + last_name[-1]

    if len(name) >= 5 and len(last_name) >= 5:
        key = name[:2] + last_name[-1] + age[-1]
    else:
        key = name[0] + age + last_name[-1]

    print(key)

main()
