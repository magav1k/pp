print("меню: ")
print("1. погулять")
print("2. уложить спать")
print("3. покормить")
print("4. выход")

choosen_action = -1

while choosen_action < 0 or choosen_action > 3:
    choosen_action = int(input("введите действие"))

if choosen_action < 0 or choosen_action>3:
    print("Ошибка. такого действия не существует")

print("Программа продолжается...")