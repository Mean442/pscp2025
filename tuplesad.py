"""main"""

def main():
    """main"""
    tup = tuple(input().split())
    target = input().strip()

    if target not in tup:
        print("Not found")
        return

    pos = tup.index(target)
    cnt = tup.count(target)

    for _ in range(cnt):
        print(" ".join([str(pos)] * cnt))

main()
