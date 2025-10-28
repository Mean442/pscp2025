"""main"""
def main():
    """main"""
    lim = int(input())
    if lim < 0:
        print("NO")
        return
    n = int(input())
    if n <= 0:
        print("NO")
        return
    stair_list = []
    i = n
    while i:
        height = int(input())
        if height <= 0:
            print("NO")
            return
        stair_list.append(height)
        i -= 1
    count = 0
    cal = 0
    j = 0
    while j < n:
        if stair_list[j] > lim:
            print("NO")
            return
        if j == n - 1 and cal + stair_list[j] <= lim:
            count += 1
            cal = 0
            break
        if stair_list[j] <= lim < cal + stair_list[j]:
            count += 1
            cal = stair_list[j]
        elif cal + stair_list[j] <= lim:
            if cal + stair_list[j] == lim:
                count += 1
                cal = 0
            else:
                cal += stair_list[j]
        j += 1
    if cal > 0:
        count += 1
    print(count)
main()
