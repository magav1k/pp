array = [10, -5, 20, 0, 30, -2]
sum = 0
count = 0
everage = 0

for i in range(len(array)):
    if array[i]>0:
        sum+=array[i]
        count+=1

everage=sum/count

print(f"Сумма: {sum}")
print(f"Количество: {count}")
print(f"Среднее: {everage} ")
