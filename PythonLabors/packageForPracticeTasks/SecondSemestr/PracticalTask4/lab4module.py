import random
import pickle
import shelve
import openpyxl

def generate(n, m):
    '''
    Функция генерации вложенной последовательности.
    :param n: количество строк
    :param m: количество столбцов
    :return: сгенерированная вложенная последовательность
    '''
    if n > 45 or m > 35:
        raise ValueError("n должно быть <= 45 и m должно быть <= 35")
    possible_values = list(range(-100, 101))
    return [random.sample(possible_values, m) for _ in range(n)]


def print_matr(matrica):
    '''
    Функция вывода вложенной последовательности в виде матрицы в консоль.
    :param matrica: исходная матрица
    '''
    for row in matrica:
        for num in row:
            print(f"{num:3d}", end=" ")
        print()


def sum_and_product(matrix, column_index):
    '''
    Функция вычисления суммы и произведения элементов введённого пользователем столбца.
    :param matrix: исходная вложенная последовательность
    :param column_index: введённый пользователем индекс столбца
    :return: сумма, произведение элементов столбца
    '''
    if not matrix or column_index < 0 or column_index >= len(matrix[0]):
        raise ValueError("Неверный индекс столбца")

    column_sum = 0
    column_product = 1

    for row in matrix:
        column_sum += row[column_index]
        column_product *= row[column_index]

    return column_sum, column_product


def new_mas(matrix, column_sum):
    '''
    Функция создания списка из элементов исходной последовательности, меньших найденной суммы элементов.
    :param matrix: исходная вложенная последовательность
    :param column_sum: сумма элементов столбца
    :return: список элементов, меньших суммы
    '''
    result = []
    for row in matrix:
        for num in row:
            if num < column_sum:
                result.append(num)
    return result


def save_to_file(filename, matrica, column_sum, column_product, new_aray):
    '''
    Функция сохранения исходной вложенной последовательности, результатов вычислений и нового списка в блокнот.
    :param filename: имя файла, в который будут записаны данные.
    :param matrica: исходная вложенная последовательность чисел.
    :param column_sum: сумма элементов выбранного столбца.
    :param column_product: произведение элементов выбранного столбца.
    :param new_aray: новый список, состоящий из элементов исходной последовательности, которые меньше значения column_sum.
    '''
    with open(filename, "w", encoding="utf-8") as file:
        file.write("Исходная матрица:\n")
        for row in matrica:
            file.write(" ".join(f"{num:3d}" for num in row) + "\n")

        file.write(f"\nСумма элементов столбца: {column_sum}\n")
        file.write(f"Произведение элементов столбца: {column_product}\n")
        file.write("\nНовый массив из элементов, меньших суммы:\n")
        if all(isinstance(row, list) for row in new_aray):
            for row in new_aray:
                file.write(" ".join(f"{num:3d}" for num in row) + "\n")
        else:
            # Если это плоский список
            file.write(" ".join(f"{num:3d}" for num in new_aray) + "\n")

def save_to_binary(filename, matrica, column_sum, column_product, new_array):
    '''
    Функция сохранения данных в бинарный файл с использованием pickle.
    :param filename: имя файла, в который будут записаны данные.
    :param matrica: исходная вложенная последовательность.
    :param column_sum: сумма элементов столбца.
    :param column_product: произведение элементов столбца.
    :param new_array: новых список из элементов, меньших суммы.
    '''
    formatted_result_mas = str(new_array)

    data = {
        "matrix": matrica,
        "column_sum": column_sum,
        "column_product": column_product,
        "new_array": formatted_result_mas
    }

    with open(filename, "wb") as file:
        pickle.dump(data, file)


def load_from_binary(filename):
    '''
    Функция загрузки данных из бинарного файла.
    :param filename: имя файла, в который будут записаны данные.
    '''
    with open(filename, "rb") as file:
        data = pickle.load(file)
    return data["matrix"], data["column_sum"], data["column_product"], data["new_array"]

def save_to_shelve(filename, matrica, column_sum, column_product, new_array):
    '''
    Функция сохранения данных с использованием shelve.
    :param filename: имя файла, в который будут записаны данные.
    :param matrica: исходная вложенная последовательность.
    :param column_sum: сумма элементов столбца.
    :param column_product: произведение элементов столбца.
    :param new_array: новый список из элементов, меньших суммы.
    '''
    with shelve.open(filename) as db:
        db["matrix"] = matrica
        db["column_sum"] = column_sum
        db["column_product"] = column_product
        db["new_array"] = new_array

def load_from_shelve(filename):
    '''
    Функция загрузки данных из shelve.
    :param filename: имя файла, в который будут записаны данные.
    '''
    with shelve.open(filename) as db:
        matrix = db.get("matrix", [])
        column_sum = db.get("column_sum", 0)
        column_product = db.get("column_product", 0)
        new_array = db.get("new_array", [])
    return matrix, column_sum, column_product, new_array


def save_to_excel(filename, matrica, column_sum, column_product, new_array):
    '''
    Функция сохранения данных в Excel файл с использованием openpyxl.
    :param filename: имя файла для сохранения.
    :param matrica: исходная воженная последовательность.
    :param column_sum: сумма элементов столбца.
    :param column_product: произведение элементов столбца.
    :param new_array: новый список из элементов меньше суммы.
    '''
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "Matrix Data"

    ws.cell(row=1, column=1, value="Исходная матрица:")
    for i, row in enumerate(matrica, start=2):
        for j, num in enumerate(row, start=1):
            ws.cell(row=i, column=j, value=num)

    last_row = len(matrica) + 3
    ws.cell(row=last_row, column=1, value="Сумма столбца:")
    ws.cell(row=last_row, column=2, value=column_sum)

    ws.cell(row=last_row + 1, column=1, value="Произведение столбца:")
    ws.cell(row=last_row + 1, column=2, value=column_product)

    ws.cell(row=last_row + 3, column=1, value="Новый массив (элементы < суммы):")
    if isinstance(new_array[0], list):  # Если вложенный список
        for i, row in enumerate(new_array, start=last_row + 4):
            for j, num in enumerate(row, start=1):
                ws.cell(row=i, column=j, value=num)
    else:
        ws.cell(row=last_row + 4, column=1, value=str(new_array))

    wb.save(filename)