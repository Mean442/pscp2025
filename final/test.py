"""main"""

# def main():
#     """main"""
#     n = int(input())
#     my_list = []
#     for i in range(n):
#         price = int(input())
#         w = int(input())
#         review = float(input())
#         value = (w * review) / price
#         my_list.append((value, price, w))
        
#     print(my_list)
#     x = max(my_list, key=lambda x: (x[0], -x[1], x[2]))
#     best_price = x[1]
#     best_w = x[2]
#     print(f"{best_price:.2f} {best_w:.2f}")
    

# main()

# def main():
#     """main"""
#     model = str(input())
#     ram = int(input())
    
    
#     laptops = {
#         "Laptop X1": {8: 25900, 16: 28900, 32: 32900},
#         "Laptop Y5": {8: 19900, 16: 23900, 32: 28900},
#         "Laptop Z Pro": {16: 35900, 32: 41900, 64: 49900}
#     }

#     x = laptops.get(model, {}).get(ram)
#     if x is not None:
#         print(x)
#     else:
#         print("Not Found")
# main()

# def main():
#     """main"""
#     n = int(input())
#     total = 0
#     table_t = {
#         "R" : {1:12, 2:18, 3:25},
#         "T" : {1:12, 2:20, 3:30},
#         "M" : {1:10, 2:15, 3:20}
#     }
    
#     table_k = {
#         "H" : 5,
#         "O" : 3,
#         "J" : 2
#     }
#     for i in range(n):
#         k_t, k_m = input().split()
#         k_m = int(k_m)
#         t_t, t_s, t_m = input().split()
#         t_s = int(t_s)
#         t_m = int(t_m)

#         total_k = table_k.get(k_t, 0) * k_m
#         total_t = table_t.get(t_t, {}).get(t_s, 0) * t_m
#         total += total_k + total_t
    
#     print(total)
    
# main()


def main():
    """main"""
    
    
    n = int(input())
    my_list = []
    for i in range(n):
        country, gold, silver, bronze = input().split()
        gold = int(gold)
        silver = int(silver)
        bronze = int(bronze)
        my_list.append((country, gold, silver, bronze))
    
    
    my_list.sort(key=lambda x:(-x[1], -x[2], -x[3], x[0]))
    
    prev_medal = None
    prev_rank = 0
    for i, (country, gold, silver, bronze) in enumerate(my_list, start=1):
        medal = (gold, silver, bronze)
        total = gold + silver + bronze
        
        if medal == prev_medal:
            rank = prev_rank
        else:
            rank = i
        
        print(f"{rank} {country} {gold} {silver} {bronze} {total}")
        
        prev_rank = rank
        prev_medal = medal
    
    
    
    
    
    
    
main()