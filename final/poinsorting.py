'''point'''
def point():
    '''point'''
    lenght = int(input())
    for _ in range(lenght):
        amount = int(input())
        box = []
        for _ in range(amount):
            location = str(input()).split()
            box.append(location)
        newbox = sorted(box, key=lambda item: ((int(item[0]) + int(item[1])),(int(item[0]))))
        for i in newbox:
            print(*i)
point()
