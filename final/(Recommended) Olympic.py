"""(Recommended) Olympic"""


def main():
    """main"""

    n = int(input())
    my_list = []
    for i in range(n):
        country, goal, silver, bronze = input().split()
        goal = int(goal)
        silver = int(silver)
        bronze = int(bronze)
        my_list.append((country, goal, silver, bronze))

    my_list.sort(key=lambda x: (-x[1], -x[2], -x[3], x[0]))

    prev = None
    prev_rank = -1
    y = len(my_list)
    for i in range(y):
        total = int(my_list[i][1]) + int(my_list[i][2]) + int(my_list[i][3])
        medals = (my_list[i][1], my_list[i][2], my_list[i][3])

        if medals == prev:
            rank = prev_rank
        else:
            rank = i + 1
        print(f"{rank} {my_list[i][0]} {my_list[i][1]} {my_list[i][2]} {my_list[i][3]} {total}")

        prev = medals
        prev_rank = rank


main()
