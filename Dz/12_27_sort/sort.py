import random

array = []
temp = 0
cur_min_i = 0
this_i = 0
min_i = 0

for _ in range(10):
    array.append(random.randint(0,100))

print(array)

for this_i in range(0, len(array)-1):

    min_i = this_i

    for cur_min_i in range(this_i + 1, len(array)):
        if array[cur_min_i] < array[min_i]: # нужно изменить знак для сорта по максимальному

            min_i = cur_min_i

    temp = array[min_i] 
    array[min_i] = array[this_i] 
    array[this_i] = temp

print(array)

    
