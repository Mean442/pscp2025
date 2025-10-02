"""color"""


C1 = (input()).strip()
C2 = (input()).strip()

color = {"Red", "Yellow", "Blue"}
com_gan = {C1, C2}

if com_gan == {"Red", "Yellow"}:
    print("Orange")
elif com_gan == {"Red", "Blue"}:
    print("Violet")
elif com_gan == {"Yellow", "Blue"}:
    print("Green")
elif C1 == C2 and C1 in color:
    print(C1)
elif C1 not in color or C2 not in color:
    print("Error")
else:
    print("Error")
