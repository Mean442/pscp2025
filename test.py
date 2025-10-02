# i = 0
# while True:  # ลูปจะทำงานตลอดเวลา
#     print(f"ค่าของ i: {i}")
#     i += 1
#     if i == 3:  # หยุดลูปเมื่อ i เท่ากับ 3
#         break


# """show a,b"""

# def even_numbers(a, b):
#     for i in range(a, b + 1):
#         if i % 2 == 0 :
#             print(i)
#             found = True
#     if not found:
#         print("No even")
# even_numbers(3, 9)


# def show_ood_squre(m, n):
#     found = False
#     for i in range(m, n + 1):
#         if i % 2 != 0:
#             print(i **2)
#             found = True
#     if not found:
#         print("No odd numbers found")
        
# show_ood_squre(4, 10)


# def show_odd_square(m, n):
#     """
#     แสดงเลขคี่ทั้งหมดในช่วง m ถึง n พร้อมยกกำลังสอง
#     """
#     found = False
#     for i in range(m, n + 1):
#         if i % 2 != 0:
#             print(i ** 2)
#             found = True
#     if not found:
#         print("No odd numbers found 💨")

# show_odd_square(4, 10)

# def sum_divisible_by_(m, n):
#     sum = 0
#     # comprehension
#     # total = sum(i for i in range(m, n + 1) if i % 5 == 0)
#     for i in range(m, n):
#         if i % 5 == 0:
#             sum += i
#     if sum == 0:
#         print("No division 5")
#     else:
#         print(sum)
# sum_divisible_by_(10, 25)


# def divisible_by_3_and_5(m, n):
#     Count = []
#     for i in range(m, n + 1):
#         if i % 3 == 0 and i % 5 == 0:
#             Count.append(i)

#     if Count:
#         print(",".join(str(num) for num in Count))
#         print(f"total is {len(Count)}")
# a = int(input())
# b = int(input())

# divisible_by_3_and_5(a, b)

# def sum_even_input():
#     user_input = int(input())
#     total = []
    
#     for i in range(user_input):
#         if i % 2 == 0:
#             total.append(i)
            
#     if len(total) == 0:
#         print("NO even")
#     else:
#         print(f"all_of_total is {total}")
        
# sum_even_input()

# def sum_even_input():
#     count = int(input())
#     total = 0
    
#     for i in range(count):
#         num = int(input({i + 1}))
#         total += num
        
#     if total == 0:
#         print("No even")
#     else:
#         print(f"all_of_total is {total}")
        
# sum_even_input()

# def sum_even_input():
#     count = int(input("กรอกจำนวนตัวเลขทั้งหมด: "))
#     total = 0

#     for i in range(count):
#         num = int(input(f"กรอกตัวเลขตัวที่ {i + 1}: "))
#         if num % 2 == 0:
#             total += num

#     if total == 0:
#         print("NO even 😢")
#     else:
#         print(f"รวมเลขคู่ทั้งหมด = {total}")
        
# sum_even_input()

# def ai_ngo():
#     count = int(input())
#     total = 0
#     for i in range(count):
#         num = int(input(f"Enter number: {i + 1} :"))
#         if num % 2 != 0 and num >= 10:
#             total += num
    
#     if total == 0:
#         print("No valid number")
#     else:
#         print(f"all_of_total_odd is {total}")
        
# ai_ngo()


import math

pi = math.pi

area = pi * 5 * 5
circum = 2 * pi * 5

print(f"{area:.2f}")
print(f"{circum:.2f}")