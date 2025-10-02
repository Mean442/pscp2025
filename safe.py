"""Safe"""


S1 = str(input())
n  = int(input())

if S1 == "H" and n == 4567:
    print("safe unlocked")
elif S1 == "H":
    print("safe locked - change digit")
elif n == 4567:
    print("safe locked - change char")
else:
    print("safe locked")

# """Safe"""
# c, n = input(), int(input())
# print("safe unlocked" if c == 'H' and n == 4567 else
#       "safe locked - change digit" if c == 'H' else
#       "safe locked - change char" if n == 4567 else
#       "safe locked")
