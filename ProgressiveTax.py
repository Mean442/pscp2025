"""ProgressiveTax"""


def main():
    """ProgressiveTax"""
    cost = int(input())
    tax = 0
    if cost >= 4000000:
        txm = cost - 4000000
        cost -= txm
        tax += txm*0.35
    if cost > 2000000:
        txm = cost - 2000000
        cost -= txm
        tax += txm*0.30
    if cost > 1000000:
        txm = cost - 1000000
        cost -= txm
        tax += txm*0.25
    if cost > 750000:
        txm = cost - 750000
        cost -= txm
        tax += txm*0.20
    if cost > 500000:
        txm = cost - 500000
        cost -= txm
        tax += txm*0.15
    if cost > 300000:
        txm = cost - 300000
        cost -= txm
        tax += txm*0.10
    if cost > 150000:
        txm = cost - 150000
        cost -= txm
        tax += txm*0.05
    if cost > 0:
        tax += 0
    print(int(tax))
main()




def main():
    """ProgressiveTax"""
    cost = int(input())
    tax = 0
    if cost >= 4000000:
        txm = cost - 4000000
        cost -= txm
        tax += txm*0.35
    if cost > 2000000:
        txm = cost - 2000000
        cost -= txm
        tax += txm*0.30
    if cost > 1000000:
        txm = cost - 1000000
        cost -= txm
        tax += txm*0.25
    if cost > 750000:
        txm = cost - 750000
        cost -= txm
        tax += txm*0.20
    if cost > 500000:
        txm = cost - 500000
        cost -= txm
        tax += txm*0.15
    if cost > 300000:
        txm = cost - 300000
        cost -= txm
        tax += txm*0.10
    if cost > 150000:
        txm = cost - 150000
        cost -= txm
        tax += txm*0.05
    if cost > 0:
        tax += 0
    print(int(tax))
main()