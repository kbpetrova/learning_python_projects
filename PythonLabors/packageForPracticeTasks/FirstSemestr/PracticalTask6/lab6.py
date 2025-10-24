from packageForPracticeTasks.FirstSemestr.PracticalTask6 import lab6module

try:
    x1 = float(input('Введите начало отрезка - '))
    x2 = float(input('Введите конец отрезка - '))
    esp = float(input('Введите значение приближения - '))
    max_iter = float(input('Введите максимальное количество итераций - '))
    print()
except ValueError:
    print('Введен неверный тип данных. Пожалуйста, попробуйте еще раз.')
    exit()
if x2 <= x1:
    raise ValueError("Интервал должен быть от 0 до Pi")
print(lab6module.newton_method(x1, x2, esp, max_iter))