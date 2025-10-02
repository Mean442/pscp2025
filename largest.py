"""large"""

def main():
    """main"""
    numa = input()
    numb = input()
    numc = input()

    result = numa + numb + numc

    if numa + numc + numb > result:
        result = numa + numc + numb
    if numb + numa + numc > result:
        result = numb + numa + numc
    if numb + numc + numa > result:
        result = numb + numc + numa
    if numc + numa + numb > result:
        result = numc + numa + numb
    if numc + numb + numa > result:
        result = numc + numb + numa

    print(int(result))

main()
