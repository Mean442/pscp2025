# """SigmaStep"""

# x = int(input())
# y = int(input())
# n = int(input())

# if n == 0 or (x < y and n < 0) or (x > y and n > 0):
#     print("error")
# else:
#     total = 0
#     for i in range(x, y, n):
#         # print(i)
#         total += i
#     print(total)


x = int(input())
y = int(input())
n = int(input())

# เงื่อนไขที่ทำให้เกิด infinite loop
if n == 0 or (x < y and n < 0) or (x > y and n > 0):
    print("error")
else:
    total = 0
    for i in range(x, y, n):
        total += i
    print(total)