count1 = int(input("введите число от: "))
count2 = int(input("введите число до: "))
multuple = 1

if count2>=count1:
    while count1<=count2:
        multuple= multuple * count1
        count1 +=1
    print(multuple)
else: 
    print("значение 2 меньше значения 1")     





