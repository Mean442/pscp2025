"""olympic"""


def main():
    """main"""
    
    n = int(input())
    bord = []
    for i in range(n):
        conntry, gold, silver, bronze = input().split()
        gold = int(gold)
        silver = int(silver)
        bronze = int(bronze)
        bord.append((conntry, gold, silver, bronze))
        
        
    bord.sort(key=lambda x: (-x[1], -x[2], -x[3], x[0]))
    
    
    prev_metal = None
    prev_rank = -1
    for i, (conntry, gold, silver, bronze) in enumerate(bord, start=1):
        metall = (gold, silver, bronze)
        total = gold + silver + bronze
        
        if metall == prev_metal:
            rank = prev_rank
        else:
            rank = i
        
        print(f"{rank} {conntry} {gold} {silver} {bronze} {total}")
        
        prev_metal = metall
        prev_rank = rank
main()