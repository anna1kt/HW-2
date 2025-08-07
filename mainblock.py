# Task 1
a = int(input("Введите первое число: "))
b = int(input("Введите второе число: "))
c = int(input("Введите третее число: "))
d = int(input("Введите четвёртое число: "))

print("Самое большое введённое число:", max(a, b, c, d))

#2 варіант

a = int(input("Введите первое число: "))
b = int(input("Введите второе число: "))
c = int(input("Введите третье число: "))
d = int(input("Введите четвёртое число: "))

if a > b and a > c and a > d:
    print("Самое большое введённое число:", a)
elif b > a and b > c and b > d:
    print("Самое большое введённое число:", b)
elif c > a and c > b and c > d:
    print("Самое большое введённое число:", c)
else:
    print("Самое большое введённое число:", d)

# Task 2

numberoftheflat = int(input("Введите номер квартиры: "))

if 1 <= numberoftheflat <= 144:
    entrancenumber = (numberoftheflat - 1) // 36 + 1
    floornumber = ((numberoftheflat - 1) % 36) // 4 + 1
    print("Квартира находится в подъезде", entrancenumber, "на этаже", floornumber)
else:
    print("Такой квартиры нет в этом доме")

# Task 3

year = int(input("Введите год: "))

if year % 4 == 0 and year % 100 != 0 or year % 400 == 0:
    print("В этом году 366 дней (високосный год)")
else:
    print("В этом году 365 дней (обычный год)")

# Task 4

a = int(input("Введите значение стороны треугольника a: "))
b = int(input("Введите значение стороны треугольника b: "))
c = int(input("Введите значение стороны треугольника c: "))

if a < b + c and b < a + c and c < a + b:
    print("Данный треугольник существует")
else:
    print("Данный треугольник не существует")
