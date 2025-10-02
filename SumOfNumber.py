"""SumOfNumber"""

target = int(input())
TOTAL = 0

while True:
    n = int(input())
    if n == -1:
        break
    TOTAL += n
    if target == TOTAL:
        break
print(TOTAL)
