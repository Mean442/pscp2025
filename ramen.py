"""Minimum"""

def main():
    """main"""
    n = int(input())
    freq = {}
    got = 0

    while got < n:
        for tok in input().split():
            w = int(tok)
            freq[w] = freq.get(w, 0) + 1
            got += 1
            if got == n:
                break

    ans = 0
    for c in freq.values():
        if c > ans:
            ans = c

    print(ans)

main()
