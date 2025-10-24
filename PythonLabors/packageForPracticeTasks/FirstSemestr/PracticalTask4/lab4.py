from packageForPracticeTasks.FirstSemestr.PracticalTask4 import lab4module

try:
    x1 = float(input('Введите начало отрезка х1 - '))
    x2 = float(input('Введите конец отрезка х2 - '))
    step = float(input('Введите шаг цикла step - '))
    a = float(input('Введите значение а - '))
    b = float(input('Введите значение b - '))
    c = float(input('Введите значение с - '))
    print()
except ValueError:
    print('Введен неверный тип данных. Пожалуйста, попробуйте еще раз.')
    exit()

print(lab4module.tabul4(x1, x2, step, a, b, c))