"""Century"""

n = int(input())

for _ in range(n):
    year = input().split()
    if year[0] == "B.E":
        year[1] = int((year[1]) - 543 )
    elif year[0] == "A.D":
        year[1] == int(year[1])
    else:
        year = "Error"