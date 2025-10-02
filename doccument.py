"""main"""


def main():
    """main"""
    m = int(input())
    n = int(input())

    group1 = {input().strip() for _ in range(m)}
    group2 = {input().strip() for _ in range(n)}

    dup = sorted(group1 & group2, reverse=True)

    if dup:
        for sid in dup:
            print(sid)
    else:
        print("Nope")

main()
