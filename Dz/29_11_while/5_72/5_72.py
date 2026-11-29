day_dist = 10 #сразу за 1 день
percent = 10/100
days=int(input("введите количество дней: "))
distant=0
today_num=1
while today_num<=days:
    distant = distant + day_dist
    if today_num!=days:
        print(f"день: {today_num}; дневная дистанция: {day_dist:.2f}")
        if today_num ==7:
            print(f"день: 7; дистанция: {distant:.2f}")
        day_dist = day_dist + day_dist * percent 
    today_num +=1
print(f"день: {days}; дневная дистанция: {day_dist:.2f} дистанция: {distant:.2f}")
