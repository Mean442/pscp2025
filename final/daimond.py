"""daimon1"""
def daimon1():
    """daimon1"""
    deep = int(input())
    width = int(input())
    box = []
    count = 0
    top = 0
    for _ in range(deep):
        text = input().split()
        box += text
    new = [int (x) for x in box]

    for i in range(width):
        for j in range(0,deep * width, width):
            count += new[i+j]
        if count > top:
            top = count
        count = 0
    print(top)
daimon1()
