import random
import openpyxl
from docx import Document
import sqlite3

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
    if isinstance(new_array[0], list):
        for i, row in enumerate(new_array, start=last_row + 4):
            for j, num in enumerate(row, start=1):
                ws.cell(row=i, column=j, value=num)
    else:
        ws.cell(row=last_row + 4, column=1, value=str(new_array))

    wb.save(filename)


def save_to_word(filename, matrica, column_sum, column_product, new_array):
    '''
    Функция сохранения данных в Word файл с использованием openpyxl.
    :param filename: имя файла для сохранения.
    :param matrica: исходная воженная последовательность.
    :param column_sum: сумма элементов столбца.
    :param column_product: произведение элементов столбца.
    :param new_array: новый список из элементов меньше суммы.
    '''
    doc = Document()

    doc.add_heading("Исходная матрица:", level=1)

    if matrica:
        table = doc.add_table(rows=len(matrica), cols=len(matrica[0]))
        table.style = 'Table Grid'
        for i, row in enumerate(matrica):
            for j, num in enumerate(row):
                table.cell(i, j).text = str(num)

    doc.add_heading("Результаты вычислений:", level=1)
    doc.add_paragraph(f"Сумма значений: {column_sum:.2f}")
    doc.add_paragraph(f"Произведение элементов: {column_product}")

    doc.add_heading("Новый массив:", level=1)
    table = doc.add_table(rows=1, cols=len(new_array))
    table.style = 'Table Grid'
    for j, num in enumerate(new_array):
        table.cell(0, j).text = str(num)

    doc.save(filename)


def save_to_sqlite(db_name, matrica, column_sum, column_product, new_array):
    '''
    Сохраняет данные в SQLite.
    :param db_name: название файла
    :param matrica: исходная вложенная последовательность
    :param column_sum: сумма элементов по столбцу
    :param column_product: произведение элементов по столбцу
    :param new_array: результирующий список
    :return:
    '''

    conn = sqlite3.connect(db_name)
    cursor = conn.cursor()

    cursor.execute("DROP TABLE IF EXISTS matrica")
    cursor.execute("DROP TABLE IF EXISTS results")

    cursor.execute("""
        CREATE TABLE matrica (
            row_values TEXT  
        )
    """)

    for row in matrica:
        row_str = ','.join(map(str, row))
        cursor.execute("INSERT INTO matrica VALUES (?)", (row_str,))

    cursor.execute("""
        CREATE TABLE results (
            column_sum INTEGER,
            column_product INTEGER,
            result_values TEXT
        )
    """)

    array_str = ','.join(map(str, new_array))
    cursor.execute("""
        INSERT INTO results VALUES (?, ?, ?)
    """, (column_sum, column_product, array_str))

    conn.commit()



