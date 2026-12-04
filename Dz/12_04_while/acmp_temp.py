count_day = 0
this_temp = 0
streak_day = 0
max_streak = 0

count_day = int(input("введите количество дней: ")) 

if count_day >1:
    print("какие температуры были?")

    while count_day>0:
        this_temp = int(input())

        if this_temp > 0:
            streak_day+=1   #если больше 0 то стрик+1
            if  streak_day > max_streak :    #если стрик больше максимального, то максимальный перепишется
                max_streak = streak_day  
        else:           #иначе стрик сбрасывается
            streak_day = 0

        count_day-=1

else : print("введите количество дней от 1")     

print(f"{max_streak} дня длилась самая длинная оттепель за период")