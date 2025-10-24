from math import *
from openpyxl import Workbook
from docx import Document
import sqlite3


def lab4(x, a, b, c):
    """
    Вычисляет результат кусочно-ломанной функции.
    :param x, a, b, c: Числа, относительно которых вычисляется результат.
    :return: Результат вычислений.
    """
    if x > 1.2:
        w = a*(x**2) + b*x + c
    elif x == 1.2:
        w = a/x + sqrt(x**2 + 1)
    else:
        w = (a + b*x)/(sqrt(x**2 + 1))
    return w


def create_bd():
    """
    Создаёт базу данных и таблицу для хранения значений.
    """
    conn = sqlite3.connect('lab4_table.db')
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS lab4_results (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            x REAL NOT NULL,
            w REAL NOT NULL
        )
    ''')
    conn.commit()
    conn.close()

def insert_into_db(x, w):
    """
    Вставляет данные в базу данных.
    :param x: Значение х.
    :param w: Значение w.
    """
    conn = sqlite3.connect('lab4_table.db')
    cursor = conn.cursor()

    cursor.execute('''
        INSERT INTO lab4_results (x, w)
        VALUES (?, ?)
    ''', (x, w))
    conn.commit()
    conn.close()

def tabul4(x1, x2, step, a, b, c):
    """
    Табулирует значение кусочно-ломанной функции, записывает результат в текстовый файл, Exсel и Word.
    :param x1: Качало отрезка.
    :param x2: Конец отрезка.
    :param step: Шаг.
    :param a, b, c: Константы из уравнения.
    :return:
    """
    print(f"{'x':>10} | {'w':>10}")
    print('-'*23)
    with open("lab4_table.txt", "w") as txt_file:
        txt_file.write(f"{'x':>10} | {'w':>10}\n")
        txt_file.write('-'*23 + '\n')

        wb = Workbook()
        ws = wb.active
        ws.title = 'lab4_table'
        ws.append(['x', 'w'])

        doc = Document()
        doc.add_heading('lab4_table', level = 1)
        table = doc.add_table(rows = 1, cols = 2)
        table.style = 'Table Grid'
        hdr_cells = table.rows[0].cells
        hdr_cells[0].text = 'x'
        hdr_cells[1].text = 'w'

        maxi = -100000
        max_x = None
        mini = 100000
        min_x = None
        summ = 0

        n = round((x2-x1)/step + 1)
        z = x1

        for x in range(1, n + 1):
            w = lab4(z, a, b, c)

            print(f'{z:10.1f} | {w:10.5f}')
            txt_file.write(f'{z:10.5f} | {w:10.5f}\n')
            ws.append([z, w])

            row_cells = table.add_row().cells
            row_cells[0].text = f'{z:.1f}'
            row_cells[1].text = f'{w:.5f}'


            if w < 0:
                summ += w
            if w < mini:
                mini = w
                min_x = z
            if w > maxi:
                maxi = w
                max_x = z

            z += step

        txt_file.write('-'*23 + '\n')
        txt_file.write(f'Max w = {maxi:.5f} with x = {max_x:.1f}\n')
        txt_file.write(f'Min w = {mini:.5f} with x = {min_x:.1f}\n')
        txt_file.write(f'Sum of negative nums = {summ}')

        doc.add_paragraph(f'\nМаксимум w = {maxi:.5f} при x = {max_x:.1f}')
        doc.add_paragraph(f'Минимум w = {mini:.5f} при x = {min_x:.1f}')
        doc.add_paragraph(f'Сумма отрицательных значений = {summ}')

        conn = sqlite3.connect('lab4_table.db')
        insert_into_db(z, w)
        conn.commit()
        conn.close()

        ws.append([''])
        ws.append(['Макс w =', maxi, 'при х =', max_x])
        ws.append(['Мин w =', mini, 'при х =', min_x])
        ws.append(['Сумма отр. =', summ])


        wb.save('lab4_table.xlsx')
        doc.save('lab4_table.docx')

    conn = sqlite3.connect('lab4_table.db')

    texts = ["Минимальное значение функции", "Максимальное значение функции", "Сумма отр. значений функции"]
    variables = [mini, maxi, summ]

    for text, v1 in zip(texts, variables):
        insert_into_db(text, v1)

    conn.commit()
    conn.close()

    print(f'\nМаксимум w = {maxi:.5f} при x = {max_x:.1f}')
    print(f'Минимум w = {mini:.5f} при x = {min_x:.1f}')
    print(f'Сумма отрицательных значений = {summ}')
    print('\nТаблица сохранена в файлы: "lab4_table.txt", "lab4_table.xlsx" и "lab4_table.docx". Данные записаны в базу данных.')

