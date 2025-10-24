from math import *
import openpyxl
from openpyxl.reader.excel import load_workbook


def equation_solve(x):
	f = sin(x) - x / 2
	return f


def derivative_found(x):
	df = cos(x) - 1 / 2
	return df


def newton_method(x1, xn, eps, max_iter, file_name="lab6_table.txt", file_name2="lab6_table.xlsx"):
    '''
    Функция нахождения корня уравнения методом Ньютона.
    :param x1: левая граница отрезка.
    :param xn: правая граница отрезка.
    :param eps: значение приближения.
    :param max_iter: максимальное количество итераций.
    :return:
    '''
    iterr = 0
    x = (xn + x1) / 2

    print(f"{'Итерация':>10} | {'x':>15} | {'f(x)':>15} | {'f\'(x)':>15}")
    print("-" * 64)

    with open(file_name, "w", encoding = "utf-8" ) as file:
        file.write(f"{'Итерация':>10} | {'x':>15} | {'f(x)':>15} | {'f\'(x)':>15} \n")
        file.write("-" * 64 + "\n")

    workbook = openpyxl.Workbook()
    sheet = workbook.active
    sheet.append(["Итерация", "x", "f(x)", "f' (x)"])
    workbook.save(file_name2)

    while iterr < max_iter:
        f = equation_solve(x)
        df = derivative_found(x)
        if df == 0:
            print("Ошибка: производная функции равна нулю. Пожалуйста, введите другие значения.")
            return
        x_new = x - f / df
        if abs(x_new - x) < eps:
            x = x_new

            with open(file_name, "a", encoding = "utf-8") as file:
                file.write(f"\nКорень найден за {iterr} итераций: х = {x:.6f}\n")

            log_iteration_to_excel(file_name2, "Результат", x, equation_solve(x), "-")

            #return
            break
        x = x_new
        iterr += 1
        df = derivative_found(x)

        print(f"{iterr:10} | {x:15.12f} | {f:15.12f} | {df:15.12f}")

        log_iteration_to_file(file_name, iterr, x, f, df)

        log_iteration_to_excel(file_name2, iterr, x, f, df)

    print(f"Корень найден за {iterr} итераций")
    print(f"Найденный корень: {x:.12f}")
    print(f"Проверкa: f({x:.12f}) = {f:.12f}")


def log_iteration_to_file(file_name, iteration, x, f, df) :
    '''
    Функция для записи данных об одной итерации в файл.
    :param file_name: Имя файла
    :param iteration: Номер итерации
    :param x: Текущее значение х
    :param f: Значение функции f(х)
    :param df: Значение производной f'(х)
    '''
    with open (file_name, "a", encoding = "utf-8") as file:
        file.write(f"{iteration:10} | {x:15.12f} | {f:15.12f} | {df:15.12f}\n")


def log_iteration_to_excel(file_name, iterr, x, f, df):
    '''
    Функция для записи данных об одной итерации в Excel файл.
    :param file_name: Имя файла
    :param iterr: Номер итерации
    :param x: Текущее значение х
    :param f: Значение функции f(х)
    :param df: Значение производной f'(х)
    '''
    try:
        workbook = load_workbook(file_name)
        sheet = workbook.active
    except FileNotFoundError:
        workbook = Workbook()
        sheet = workbook.active
        sheet.append(["Итерация", "x", "f(x)", "f' (x)"])
    sheet.append([iterr, x, f, df])
    workbook.save(file_name)

