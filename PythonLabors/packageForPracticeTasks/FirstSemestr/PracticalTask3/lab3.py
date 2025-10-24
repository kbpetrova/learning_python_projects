from packageForPracticeTasks.FirstSemestr.PracticalTask3 import lab3module

try:
    x = float(input('Введите значение х - '))
    y = float(input('Введите значение y - '))
    a = float(input('Введите значение a - '))
    print()
except ValueError:
    print('Введен неверный тип данных. Пожалуйста, попробуйте еще раз.')
    exit()

print(lab3module.lab3(x, y, a))
