count1 = -10
count2 = int(input("введите число "))
sum = 0

if count2>=500:
    while count1<=count2:
        sum= sum + count1
        count1 +=1
    print(sum)
else: 
    print("введено число меньше -10")      
