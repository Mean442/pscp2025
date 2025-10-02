# '''Heads and Legs'''

# def main():
#     '''Main'''

#     pet = int(input())
#     leg = int(input())

#     y_value = (leg - (4 * pet)) / -2
#     x_value = pet - y_value

#     if y_value < 0 or x_value < 0:
#         print('Impossible')
#         return

#     if x_value - int(x_value) != 0 or y_value - int(y_value) != 0:
#         print('Impossible')
#         return

#     print(int(x_value), int(y_value))


# main()

"""Heads and Legs"""

def main():
    """Main"""
    a = int(input())
    b = int(input())


    if (b - 2 * a) % 2:
        print("Impossible")
        return

    r = (b - 2 * a) // 2
    n = a - r

    if r < 0 or n < 0:
        print("Impossible")
    else:
        print(r, n)


main()
