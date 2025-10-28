"""(Recommended) iPhone 13 Again"""


def main():
    """main"""
    model = input()
    cap_val, cap_unit = input().split()
    cap_val = int(cap_val)


    table = {
        "iPhone 13 mini" : {
            (128, "GB"): 25900,
            (256, "GB"): 29900,
            (512, "GB"): 37900
        },
        "iPhone 13" : {
            (128, "GB"): 29900,
            (256, "GB"): 33900,
            (512, "GB"): 41900
        },
        "iPhone 13 Pro" : {
            (128, "GB"): 38900,
            (256, "GB"): 42900,
            (512, "GB"): 50900,
            (1, "TB"): 58900
        },
        "iPhone 13 Pro Max" : {
            (128, "GB"): 42900,
            (256, "GB"): 46900,
            (512, "GB"): 54900,
            (1, "TB"): 62900
        },
    }


    price = table.get(model, {}).get((cap_val, cap_unit))

    if price is not None:
        print(price)
    else:
        print("Not Available")


main()
