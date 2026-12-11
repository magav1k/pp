person_record=0 #оценка 
max_mark = -1 #макс оценка
count_max_mark = 0 #количество макс оценок
num_this_mark = 0 #номер текущей оценки
num_first = 0 #номер 1 максимальной
num_last = 0 # номер последней максимальной

while person_record>-1:

    if person_record>-1:
        person_record=int(input("введите оценку: "))

        num_this_mark+=1

        if max_mark<person_record:  #нашли максимальную оценку
            max_mark=person_record  #запомнили её
            count_max_mark=0    #обнулили счетчик, тк нашли максимальную
            count_max_mark+=1   #максимальных оценок +1
            num_first=num_this_mark     #номер первой тк мы ее только нашли , но если она одна, то она и последняя
            num_last=num_this_mark 
        elif max_mark==person_record:   #если мы встретили дальше такую же макс оценку
            count_max_mark+=1 
            num_last=num_this_mark    

print(f"{max_mark} {count_max_mark} {num_first} {num_last}")

            
