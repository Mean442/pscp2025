'''isPrime_large'''
def main():
    '''isPrime_large'''
    n = int(input())

    if n < 2:
        print("NO")
    else:
        prime = True
        for i in range(2, n):
            if n % i == 0:
                prime = False
                break
        if prime:
            print("YES")
        else:
            print("NO")
main()
