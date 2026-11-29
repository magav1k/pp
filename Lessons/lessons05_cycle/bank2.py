money = 0
percent = 0
current_year = 0
final_money = 0
start_money = 0

money = float(input("введите сумму денег которую вы кладете в банк: "))

final_money = float(input("введите сумму денег, к которой вы хотите прийти: "))

percent = float(input("введите процент, который вам назначил банк: "))

current_year = 0

while money < final_money:
    current_year += 1

    money = money + money * percent / 100

    print(f"Прошел {current_year} год, сумма на счету = {money:.2f}") #убираение точек после запятой

print(f"Чтобы на счету получить {money:.2f} Вам понадобиться {current_year} лет" )




