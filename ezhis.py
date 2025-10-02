"""main"""


def main():
    """main"""
    text = input().strip()
    freq = {}


    for ch in text:
        if ch.isalpha():
            if ch in freq:
                freq[ch] += 1
            else:
                freq[ch] = 1


    for i in range(26):
        lower = chr(ord('a') + i)
        upper = chr(ord('A') + i)
        if lower in freq:
            print(f"{lower} = {freq[lower]}")
        if upper in freq:
            print(f"{upper} = {freq[upper]}")

main()
