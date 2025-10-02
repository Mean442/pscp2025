"""999 Pairing"""


def main():
    """main"""

    N = int(input())
    code1 = str(input().strip())
    code2 = str(input().strip())

    count_wrong = 0
    for i in range(N):
        id_1 = int(code1[i])
        id_2 = int(code2[i])
        if id_1 + id_2 != 9:
            count_wrong += 1

    if not count_wrong:
        print("YES")
    else:
        print(f"NO {count_wrong}")
main()
