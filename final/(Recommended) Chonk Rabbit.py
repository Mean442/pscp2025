"""(Recommended) Chonk Rabbit"""


def main():
    """main"""
    type = input()
    wd = input()
    age = int(input())
    
    if age <= 23 and wd == "Weekday" and type == "Student":
        print("FREE")
    elif age >= 60 and type == "Senior":
        print("FREE")
    elif age <= 10:
        print("FREE")
    else:
        print("PAY")
main()
