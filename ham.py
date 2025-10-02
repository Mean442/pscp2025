'''ham'''
def main():
    '''ham'''
    t1 = input()
    t2 = input()
    count = 0
    n = len(t1)

    for i in range(n):
        if t1[i] != t2[i]:
            count += 1
    print(count)
main()
