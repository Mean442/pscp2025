"""Season"""

def main():
    """main"""
    month = int(input())
    day  = int(input())

    if month in [1, 2, 3]:
        season = "winter"
    elif month in [4, 5, 6]:
        season = "spring"
    elif month in [7, 8, 9]:
        season = "summer"
    else :
        season = "fall"

    if day >= 21 and not month % 3:
        next_season = {
            "winter": "spring",
            "spring": "summer",
            "summer": "fall",
            "fall": "winter"
        }
        season = next_season[season]
    print(season)
main()
