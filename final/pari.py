'''B-pair'''
def b_pair():
    '''pair'''
    user = input()
    stack = {}
    res = []
    for i in user:
        val = stack.keys()
        if i not in val:
            stack[i] = 1
        else:
            stack[i] += 1
    for key,value in stack.items():
        if value % 2:
            res.append(key)
    if res:
        print(*res,sep='')
    else:
        print("fully paired")
b_pair()