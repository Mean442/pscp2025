'''short'''
def short():
    '''short'''
    start = end = None
    out = ""
    first = True

    while True:
        n = int(input())
        if n == -1:
            break
        if start is None:
            start = end = n
        elif n == end + 1:
            end = n
        else:
            if first:
                out += f"{start}" if start == end else f"{start}-{end}"
                first = False
            else:
                out += ", " + (f"{start}" if start == end else f"{start}-{end}")
            start = end = n
    if start is not None:
        if first:
            out += f"{start}" if start == end else f"{start}-{end}"
        else:
            out += ", " + (f"{start}" if start == end else f"{start}-{end}")
    print(out)
short()
