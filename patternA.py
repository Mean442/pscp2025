"""patturn A"""


n = int(input())

for row in range(0, n):
    count = 0
    for col in range(n - row - 1):
        print(" ", end="")
    for col in range(row + 1):
        print("*", end="")
        if count < row:
            print("A", end="")
            count += 1
    print() #ตบบบรทัด