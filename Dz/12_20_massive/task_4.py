# nums=[]
# n=int(input("введи количество чисел: "))

# this_num=0

# print("введи числа: ")
# for _ in range(n):

#     this_num=int(input())
#     if this_num<0:
#         this_num=0
#     nums.append(this_num)

# print(nums)
# ===============================

nums=[]
n=int(input("введи количество чисел: "))

this_num=0

print("введи числа: ")

for _ in range(n):
    this_num=int(input())
    nums.append(this_num)

for i in range(len(nums)):
    if nums[i]<0:
        nums[i]=0

print(nums)