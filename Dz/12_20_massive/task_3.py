nums=[]
n=int(input("введи количество чисел: "))

this_num=0
min_temp=0
max_temp=0

print("введи числа: ")

for i in range(n):
    this_num=int(input())

    nums.append(this_num)

    if i==1:
        min_temp=this_num
        max_temp=this_num

    if min_temp>this_num:
        min_temp=this_num    
    if max_temp<this_num:
        max_temp=this_num       

    
print(f"max: {max_temp} min: {min_temp}")