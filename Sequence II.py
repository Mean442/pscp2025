"""Sequence II"""


n = int(input())

for i in range(n):
    for j in range(n):
        if j < n - 1:
            print(i + j * n, end=' ')
        else:
            print(i + j * n, end='')
    print()
