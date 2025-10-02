"""Day2011"""

def main():
    """main"""
    d = int(input())
    m = int(input())

    days_in_month = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]

    start_day = 0

    total_days = 0
    for i in range(m - 1):
        total_days += days_in_month[i]

    total_days += (d - 1)


    day_index = (start_day + total_days) % 7

    day_name = ["Saturday", "Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]

    print(day_name[day_index])

main()
