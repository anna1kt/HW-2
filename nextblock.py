# Task 1

ticket = int(input("Введите четырёхзначное число: "))

if 1000 <= ticket <= 9999:
    n1 = ticket // 1000       
    n2 = (ticket // 100) % 10   
    n3 = (ticket // 10) % 10  
    n4 = ticket % 10           

    if n1 + n2 == n3 + n4:
        print("Это счастливый билет")
    else:
        print("Это обычный билет")
else:
    print("Нужно ввести ЧЕТЫРЁХзначное число!")

# Task 2

some_number = int(input("Введите шестизначное число: "))
if some_number >= 100000 and some_number <= 999999:
  n1 = some_number // 100000
  n2 = some_number % 100000 // 10000
  n3 = some_number % 10000 // 1000
  n4 = some_number % 1000 // 100
  n5 = some_number % 100 // 10
  n6 = some_number % 10 // 1
  if n1 == n6 and n2 == n5 and n3 == n4:
    print("Число является палиндромом")
  else:
    print("Число не является палиндромом")
else:
  print("Неверное число")

# Task 3

x = float(input("Введите координату x: "))
y = float(input("Введите координату y: "))

if x**2 + y**2 <= 4**2:
    print("Точка лежит внутри круга")
else:
    print("Точка лежит вне круга")

# Task 4

x = float(input("Введите координату x: "))
y = float(input("Введите координату y: "))

n1 = (x - 0)*(4 - 0) - (y - 0)*(4 - 0)
n2 = (x - 4)*(1 - 4) - (y - 4)*(6 - 4)
n3 = (x - 6)*(0 - 1) - (y - 1)*(0 - 6)

if (n1 >= 0 and n2 >= 0 and n3 >= 0) or (n1 <= 0 and n2 <= 0 and n3 <= 0):
    print("Точка внутри треугольника")
else:
    print("Точка вне треугольника")