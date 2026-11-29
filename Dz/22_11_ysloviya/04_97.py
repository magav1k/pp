num1=int(input("введите 1 число: "))
num2=int(input("введите 2 число: "))
num3=int(input("введите 3 число: "))
big_num =0
litl_num =0
medium_num=0
if num1!=num2!=num3:
    big_num = max(num1,num2,num3)
    litl_num = min(num1,num2,num3)
    medium_num = num1+num2+num3-big_num-litl_num
    print(f"самое большое: {big_num}  среднее: {medium_num} самое маленькое: {litl_num}")
else : print("введите разные числа")    
