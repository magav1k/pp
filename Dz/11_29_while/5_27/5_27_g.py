count1 = int(input("введите число от: "))
count2 = int(input("введите число до: "))
sum = 0

if count2>=count1:
    while count1<=count2:
        sum= sum + count1
        count1 +=1
    print(sum)
else: 
    print("значение 2 меньше значения 1")    