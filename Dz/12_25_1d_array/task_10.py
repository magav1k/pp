array = [5, -2, -3, 8 , 0, -4, -1]

for i in range(len(array)-1, -1, -1):
    if array[i] < 0:
        array.pop(i)

print(array)            