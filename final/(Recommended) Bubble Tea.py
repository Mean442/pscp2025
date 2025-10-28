"""main"""

def main():
    """main"""

    k_type, k_level = input().split()
    k_level = int(k_level)

    t_type, t_level, t_many = input().split()
    t_level = int(t_level)
    t_many = int(t_many)

    k_map = {
        "H" : 5,
        "O" : 3,
        "J" : 2
    }

    t_map = {
        "R" : {1: 12, 2: 18, 3: 25},
        "T" : {1: 15, 2: 20, 3: 30},
        "M" : {1: 10, 2: 15, 3: 20},
    }

    k_total = k_map[k_type] * k_level
    t_total = t_map[t_type][t_level] * t_many

    x  = k_total + t_total
    print(x)
main()
