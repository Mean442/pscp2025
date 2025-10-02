"""Vowal"""

count = int(input())
X = 0
v = ["A", "E", "I", "O", "U"]
for _ in range(count):
    N = str(input())
    N = N.upper().strip()
    _ += 1
    if N in v:
        X += 1
print(X)
