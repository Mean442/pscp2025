"""main"""
def cal(num):
    """main"""
    press = 0
    length_of_n = len(str(num))
    if num == 1:
        return 1
    for i in range(1, length_of_n + 1):
        start = 10**(i - 1)
        end = min(num, 10**i - 1)
        if start > num:
            break
        count = end - start + 1
        press += count * i
    press += (num - 1)
    press += 1
    return press
number = int(input())
print(cal(number))
