nums=[]

n=int(input("введи количество чисел: "))
this_num=0

print("введи числа: ")

for _ in range(n):
    this_num=int(input())
    nums.append(this_num)
    
print(nums)
print(nums[0])
print(nums[n-1])