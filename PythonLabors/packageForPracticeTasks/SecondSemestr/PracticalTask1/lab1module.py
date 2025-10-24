import random


def generate_random_list(size, lower_bound, upper_bound):
    '''
    Генерирует список из случайных чисел.
    :param size: количество элементов в списке.
    :param lower_bound: нижняя граница значений.
    :param upper_bound: верхняя граница значений.
    :return: список случайных чисел.
    '''
    return [random.randint(lower_bound, upper_bound) for _ in range(size)]

def calculate_sum(lst):
    '''
    Вычисляет сумму элементов исходного списка кратных трём и не кратных четырём.
    :param lst: исходный список из случайных чисел.
    :return: сумма элементов по условию.
    '''
    summ = 0
    for i in lst:
        if (i % 3 == 0) and (i % 4 != 0):
            summ += i
    return summ

def find_indices(lst, found_sum):
    '''
    Создаёт новый список из индексов элементов исходного списка, меньших найденной суммы.
    :param lst: исходный список.
    :param found_sum: найденная сумма элементов.
    :return:
    '''
    result = []
    for i in range(len(lst)):
        if lst[i] < found_sum:
            result.append(i)
    return result

