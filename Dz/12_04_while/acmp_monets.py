count_monet = 0
this_monet = 0
need_around = 0
monet_0=0
monet_1=0 

count_monet = int(input("введите количество монет: ")) 
if count_monet >1:
    print("какие стороны?")
    while count_monet>0:
        this_monet = int(input())

        if this_monet == 0:
            monet_0+=1
        elif this_monet == 1:
            monet_1+=1
        else:
            print("ошибка, вводите только 0 или 1")    
            count_monet = 0

        count_monet-=1
else : print("введите количество монет от 1")     
print(f"нужно перевернуть минимум: {min(monet_1,monet_0)}")