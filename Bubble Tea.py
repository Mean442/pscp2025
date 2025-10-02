"""Bubble Tea"""
# data = map(int, input().split())

def main():
    """kaimook input"""
    k_type, k_level = input().split()
    k_level = int(k_level)

    t_type, t_level, t_other = input().split()
    t_level = int(t_level)
    t_other = int(t_other)

    k_map = {"H": 5, "O": 3, "J": 2}
    t_map = {
        "R": {1: 12, 2: 18, 3: 25},
        "T": {1: 15, 2: 20, 3: 30},
        "M": {1: 10, 2: 15, 3: 20}
    }

    k_total = k_map.get(k_type, 0) * k_level
    t_total = t_map.get(t_type, {}).get(t_level, 0) * t_other

    print(k_total + t_total)

main()
