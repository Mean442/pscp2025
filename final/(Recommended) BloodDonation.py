"""(Recommended) BloodDonation"""


def main():
    """main"""
    age = int(input())
    w = int(input())
    time = int(input())

    can_donate = True
    if age < 17 or age > 70:
        can_donate = False
    elif w < 45:
        can_donate = False
    elif age > 55 and not time:
        can_donate = False
    elif age == 17:
        vetify = input()
        if vetify != "True":
            can_donate = False
    elif 60 <= age <= 70:
        medical = input()
        if medical != "True":
            can_donate = False


    if can_donate:
        print("Yes")
    else:
        print("No")
main()
