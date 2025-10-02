"""Christmas Light"""

START = str(input())
L = int(input())

light = {"R": "Red", "G": "Green", "B": "Blue"}
COLOR = "RGB"

i = COLOR.index(START)

for _ in range(L):
    _ += 1
    print(light[COLOR[i]], end = " ")
    i = (i + 1) % 3
