"""fiveX"""


N = int(input())


for i in range(1, N+1):
    if i % 5:
        print("*", end="")
    else:
        print("X", end="")
