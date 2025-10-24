from math import *
from packageForPracticeTasks.FirstSemestr.PracticalTask2 import lab2module

try:
    x = float(input('Введите значение х - '))
    y = float(input('Введите значение y - '))
except ValueError:
    print('Введен неверный тип данных. Пожалуйста, попробуйте еще раз.')
    exit()
if cos(x) == 0:
    print('Ошибка: деление на ноль. Пожалуйста, введите другие значения.')
    exit()
rezult, a, b, c, d, e, f = lab2module.lab2(x, y)
print(rezult)
print(a)
print(b)
print(c)
print(d)
print(e)
print(f)
