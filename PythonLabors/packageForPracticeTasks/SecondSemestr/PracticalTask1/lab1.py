from packageForPracticeTasks.SecondSemestr.PracticalTask1 import lab1module

try:
    lenn = int(input('Введите размер генерируемого списка: '))
    up = int(input('Введите верхнюю границу значений списка: '))
    down = int(input('Введите нижнюю границу значений списка: '))
    print()
except ValueError:
    print('Введен неверный тип данных. Пожалуйста, попробуйте еще раз.')
    exit()
if up <= down:
    print('Верхняя граница должна быть строго больше нижней. Пожалуйста, попробуйте ещё раз.')
    exit()

random_list = lab1module.generate_random_list(lenn, down, up)
summ = lab1module.calculate_sum(random_list)
print('Исходный список:', random_list)
print('Найденная сумма значений:', summ)
print('Сформированный список индексов:', lab1module.find_indices(random_list, summ))


