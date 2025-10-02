'''LastStand'''
def main():
    '''laststand'''
    x = input().strip()

    x = x.strip("[]")
    a = x.split(",")
    for i in a:
        i = i.strip()
        print(int(i) % 10)

main()
