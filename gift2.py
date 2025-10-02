"""main"""

def find_even(n):
    """main"""
    if not n:
        return None
    w = int(input())
    if not w % 2:
        return w
    return find_even(n - 1)

def main():
    """caldi"""
    print(find_even(8))

main()
