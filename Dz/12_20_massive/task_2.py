nums=[]
n=int(input("введи количество чисел: "))
this_num=0
even_nums=0
print("введи числа: ")

for _ in range(n):
    this_num=int(input())
    nums.append(this_num)
    if this_num%2==0:
        even_nums+=1
print(f"четных: {even_nums}")