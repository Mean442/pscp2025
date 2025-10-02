'''BIGFRAME'''
def main():
    '''bigframe'''
    s1 = input().rstrip()
    s2 = input().rstrip()
    s3 = input().rstrip()
    s4 = input().rstrip()
    s5 = input().rstrip()

    max_len = max(len(s1), len(s2), len(s3), len(s4), len(s5))
    width = max_len + 4

    print("*" * width)
    for i in (s1, s2, s3, s4, s5):
        if i == 1:
            print("* " + i + " *")
        else:
            print("* " + i + " " * (max_len - len(i)) + " *")
    print("*" * width)

main()
