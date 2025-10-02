"""pong"""


n = int(input())

if not n % 3 or str(n).endswith("3"):
    print("PONG")
else:
    print(n)
