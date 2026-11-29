count1 = int(input("введите число: "))
sum = 0
if count1<=500:
    while count1<=500:
        sum= sum + count1
        count1 +=1
    print(sum)    
else: 
    print("введено число равное или больше 500")        
