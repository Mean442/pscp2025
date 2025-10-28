'''saint'''
def main():
    '''saint'''
    total_seconds = int(input())
    target_punches = int(input())
    S_T = 0
    P_actual = 0
    punches_per_cycle = 331
    seconds_per_cycle = 6
    if target_punches <= 0:
        S_T = 0
        P_actual = 0
    else:
        num_cycles = (target_punches - 1) // punches_per_cycle
        remaining_punches = (target_punches - 1) % punches_per_cycle + 1
        S_T = num_cycles * seconds_per_cycle
        P_actual = num_cycles * punches_per_cycle
        if remaining_punches <= 165:
            S_T += 2
            P_actual += 165
        elif remaining_punches <= 330:
            S_T += 4
            P_actual += 330
        else:
            S_T += 6
            P_actual += 331
    if total_seconds <= S_T:
        num_cycles_total = total_seconds // seconds_per_cycle
        extra_seconds_total = total_seconds % seconds_per_cycle
        total_punches = num_cycles_total * punches_per_cycle
        if extra_seconds_total >= 2:
            total_punches += 165
        if extra_seconds_total >= 4:
            total_punches += 165
        print(total_punches)

    elif total_seconds == S_T + 1:
        print(P_actual)
    else:
        num_normal_punch_seconds = total_seconds - (S_T + 1)
        normal_punches = num_normal_punch_seconds * 12
        total_punches = P_actual + normal_punches
        print(total_punches)
main()
