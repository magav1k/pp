array = [5, 2, 5, 8, 2, 3, 8, 5]
array_before = []

for i in range(len(array)):

    is_uniqe = True

    for j in range(len(array_before)):
       
        if array_before[j]==array[i]:
            is_uniqe=False
            break

    if is_uniqe == True  :        
        array_before.append(array[i])    

print(array_before)        

