"""Top Test Score"""

n = int(input())
MAX_SCORE = -1 #เพราะถ้ามีคนได้ 0 คะแนนต่ำสุดเลยเป็น -1
MAX_PERSON = 0

for _ in range(1, n+1):
    s = int(input())
    _ += 1
    if s > MAX_SCORE:
        MAX_SCORE = s
        MAX_PERSON = 1
    elif s == MAX_SCORE:
        MAX_PERSON += 1

print(MAX_SCORE)
print(MAX_PERSON)
