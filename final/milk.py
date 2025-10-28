'''milk'''
def main():
    '''main'''
    a = int(input())
    b = int(input())
    c = int(input())
    d = int(input())
    total_milk = d // a
    caps = total_milk
    if b > 0:
        while caps >= b:
            exchange = (caps // b) * c
            total_milk += exchange
            caps = (caps % b) + exchange
    print(total_milk)
main()
