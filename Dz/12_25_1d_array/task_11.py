import random

array=[]

for _ in range(20):
    current_numder=0
    is_find=False

    while is_find==False:
        current_numder=random.randint(1,20)

        is_find = True
        for item in array:
            if item == current_numder:
                is_find = False
                break
    array.append(current_numder)

print(array)    
               