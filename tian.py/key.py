'''KEY'''
def main():
    '''key'''

    idcard = input().strip()
    con1 = 0
    for i in idcard:
        con1 += int(i)
    con2 = int(idcard[-3:]) * 10
    con3 = con1 + con2
    if con3 > 9999:
        con3 = int(str(con3)[-4:])
    elif con3 < 1000:
        con3 += 1000
    print(f"{con3:04d}")
main()
