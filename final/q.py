"""main"""


def main():
    """main"""
    s = int(input())
    text = input()
    res = ''
    for c in text:
        if 'A' <= c <= 'Z':
            res += chr((ord(c) - ord('A') + s) % 26 + ord('A'))
        elif 'a' <= c <= 'z':
            res += chr((ord(c) - ord('a') + s) % 26 + ord('a'))
        else:
            res += c
    print(res)
main()
