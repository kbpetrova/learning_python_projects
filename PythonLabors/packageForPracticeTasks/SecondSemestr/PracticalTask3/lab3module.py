import sqlite3
import openpyxl
from docx import Document
from fpdf import FPDF
import os
import csv
import numpy as np
import matplotlib.pyplot as plt
import pandas as pd


def create_db():
    '''
    Функция формирования БД.
    :return: -
    '''
    connection = sqlite3.connect("students.db")
    cursor = connection.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS students (
            name TEXT,
            math INTEGER,
            physics INTEGER
        )
    """)
    cursor.execute("DELETE FROM students")
    students_data = [
        ("Анохина Елизавета", 4, 5),
        ("Головин Иван", 3, 4),
        ("Данилов Евгений", 3, 5),
        ("Игнатьев Андрей", 5, 5),
        ("Нефёдова Дарья", 3, 3),
        ("Никифоров Фёдор", 4, 4),
        ("Федотов Сергей", 2, 2)
    ]
    cursor.executemany("INSERT INTO students (name, math, physics) VALUES (?, ?, ?)", students_data)
    connection.commit()
    connection.close()


def get_students_from_db():
    '''
    Функция считывания данных с БД.
    :return: список студентов из базы данных.
    '''
    connection = sqlite3.connect("students.db")
    cursor = connection.cursor()
    cursor.execute("SELECT name, math, physics FROM students")
    students = [{"name": row[0], "math": row[1], "physics": row[2]} for row in cursor.fetchall()]
    connection.close()
    return students


def find(students):
    '''
    Функция нахождения результирующего списка студентов.
    :param students: исходный список студентов.
    :return: результирующий список студентов, количество студентов попавших в этот список
    '''
    rez_spisok = []
    counter = 0
    for student in students:
        student["score"] = student["math"] + student["physics"]
        if (student["score"] % 3 == 0) or (student["score"] % 4 == 0):
            rez_spisok.append(student)
            counter += 1
    return rez_spisok, counter


def save_to_excel(rez_spisok):
    '''
    Функция записи результирующего списка в Excel.
    :param rez_spisok: результирующий список студентов
    :return: -
    '''
    workbook = openpyxl.Workbook()
    sheet = workbook.active
    sheet.title = "Подходящие студенты"
    sheet.append(["Студент", "Оценки"])
    for student in rez_spisok:
        sheet.append([student["name"], student["math"], student["physics"]])
    workbook.save("spisok.xlsx")
    print("Результаты сохранены в файл Excel")


def save_to_word(students, rez_spisok):
    '''
    Функция записи исходного и результирующего списков в Word.
    :param students: исходный список студентов
    :param rez_spisok: результирующий список студентов
    :return: -
    '''
    doc = Document()
    doc.add_heading("Список студентов", level=1)
    for student in students:
        doc.add_paragraph(f"{student['name']} - Математика: {student['math']}, Физика: {student['physics']}")

    doc.add_heading ("Результирующий список студентов", level=1)
    for student in rez_spisok:
        doc.add_paragraph(f"{student ['name'] } - Математика: {student['math']}, Физика: {student['physics']}")

    doc.save("Списки в Word.docx")
    print ("Результаты сохранены в файл Word")


def save_to_pdf(students):
    '''
    Функция записи исходного списка в PDF.
    :param students: исходный список студентов
    :return: -
    '''
    pdf = FPDF()
    pdf.add_page()
    pdf.add_font("Arial", "", os.path.join("C:\\Windows\\Fonts", "arial.ttf"), uni=True)
    pdf.set_font("Arial", size=12)

    pdf.cell (200, 10, "Список студентов", ln=True, align='C')
    pdf.ln(5)
    for student in students:
        pdf.cell(200, 10, f"{student ['name' ] } - Математика: {student['math']}, Физика: {student['physics']}", ln=True)

    pdf.output ("Cписки.pdf")
    print ("Результаты сохранены в файл PDF")


def save_to_csv(original_list, filtered_list):
    '''
    Функция записи исходного и результирующего списков в CSV.
    :param original_list: исходный список студентов
    :param filtered_list: результирующий список студентов
    :return: -
    '''
    with open("students lists.csv", mode="w", newline="", encoding="utf-8-sig") as file:
        writer = csv.writer(file)
        writer.writerow(["Исходный список студентов"])
        for student in original_list:
            writer.writerow([student["name"], student["math"], student["physics"]])

        writer.writerow([])
        writer.writerow(["Результирующий список студентов"])
        for student in filtered_list:
            writer.writerow([student["name"], student["math"], student["physics"]])
    print ("Результаты сохранены в students_lists.csv")


def diagram_student(students):
    '''
    Функция отображения исходных данных на диаграмме.
    :param students: исходный список студентов
    :return: -
    '''
    names = [student ["name"] for student in students]
    math_scores = [student["math"] for student in students]
    physics_scores = [student ["physics"] for student in students]
    x = np.arange(len(names))
    width = 0.35

    fig, ax = plt.subplots()
    rects1 = ax.bar(x - width/2, math_scores, width, label='Математика' )
    rects2 = ax.bar(x + width/2, physics_scores, width, label='Физика')

    ax.set_xlabel("Студенты")
    ax.set_ylabel("Оценки")
    ax.set_title("Оценки студентов по предметам")
    ax.set_xticks(x)
    ax.set_xticklabels(names, rotation=45, ha="right")
    ax.legend()

    plt.tight_layout()
    plt.show()


def calculate(csv_file):
    '''
    Функция вычисления среднего роста.
    :param csv_file: исходный файл, содержащий список с данными о среднем росте мужчин и женщин в сантиметрах и футах в разных странах
    :return: средний рост мужчин и женщин в см
    '''
    sum_male_height = 0
    sum_female_height = 0
    male_count = 0
    female_count = 0

    with open (csv_file, newline='', encoding='utf-8') as file:
        reader = csv.DictReader(file)
        for row in reader:
            if 'Male Height in Cm' in row and 'Female Height in Cm' in row:
                sum_male_height += float(row['Male Height in Cm'])
                sum_female_height += float(row['Female Height in Cm'])
                male_count += 1
                female_count += 1

    avg_male_height = sum_male_height / male_count if male_count > 0 else 0
    avg_female_height = sum_female_height / female_count if female_count > 0 else 0

    return avg_male_height, avg_female_height


def calculate_pandas(csv_file):
    '''
    Функция вычисления среднего роста с использованием библиотеки pandas.
    :param csv_file: исходный файл, содержащий список с данными о среднем росте мужчин и женщин в сантиметрах и футах в разных странах
    :return: средний рост мужчин и женщин в см
    '''
    df = pd.read_csv(csv_file)

    avg_male_height = df ["Male Height in Cm"].mean()
    avg_female_height = df ["Female Height in Cm"].mean()

    return avg_male_height, avg_female_height


def filter_countries(csv_filename):
    '''
    Функция фильтрации по заданному условию.
    :param csv_filename: исходный файл, содержащий список с данными о среднем росте мужчин и женщин в сантиметрах и футах в разных странах
    :return: список с названиями стран и средним ростом мужчин по заданному условию
    '''
    filtered_countries = []

    with open(csv_filename, mode='r', encoding='utf-8') as file:
        reader = csv.DictReader(file)
        for row in reader:
            male_height = float(row["Male Height in Cm"])
            if 175 <= male_height <= 179:
                filtered_countries.append((row["Country Name"], male_height))

    return filtered_countries


def filter_countries_pandas(csv_filename):
    '''
    Функция фильтрации по заданному условию с использованием pandas.
    :param csv_filename: исходный файл, содержащий список с данными о среднем росте мужчин и женщин в сантиметрах и футах в разных странах
    :return: список с названиями стран и средним ростом мужчин по заданному условию
    '''
    df = pd.read_csv(csv_filename)
    df ["Male Height in Cm"] = pd.to_numeric(df["Male Height in Cm"], errors="coerce")
    filtered_df = df [(df["Male Height in Cm"] >= 175) & (df ["Male Height in Cm"] <= 179)]
    return filtered_df[["Country Name", "Male Height in Cm"]]


#без pandas
def find_shortest(csv_filename):
    '''
    Функция, находящая страны с самыми низкими мужчинами и женщинами.
    :param csv_filename: исходный файл, содержащий список с данными о среднем росте мужчин и женщин в сантиметрах и футах в разных странах
    :return:
    '''
    with open (csv_filename, newline='', encoding='utf-8') as csvfile:
        reader = csv.DictReader(csvfile)
        data = list(reader)

    shortest_male = min(data, key=lambda x: float(x["Male Height in Cm"]))
    shortest_female = min(data, key=lambda x: float(x["Female Height in Cm"]))

    return shortest_male["Country Name"], shortest_female["Country Name"]


#с pandas
def find_shortest_pandas(csv_filename):
    '''
    Функция, находящая страны с самыми низкими мужчинами и женщинами с использованием библиотеки pandas.
    :param csv_filename: исходный файл, содержащий список с данными о среднем росте мужчин и женщин в сантиметрах и футах в разных странах
    :return:
    '''
    df = pd.read_csv(csv_filename)

    shortest_male = df.nsmallest(10, "Male Height in Cm")[["Country Name", "Male Height in Cm"]]
    shortest_female = df.nsmallest(10, "Female Height in Cm")[["Country Name", "Female Height in Cm"]]

    return shortest_male, shortest_female


def output_results():
    '''
    Функция вывода результатов в консоль
    :return: результаты вычислений по условиям задач
    '''
    create_db()
    students = get_students_from_db()
    print("Список студентов в базе данных:")
    for student in students:
        print(f"{student['name']} - Математика: {student['math']}, Физика: {student['physics']}")

    rez_spisok, colvo = find(students)

    print()
    print("Результирующий список студентов:")
    for student in rez_spisok:
        print(f"{student['name']} - Математика: {student['math']}, Физика: {student['physics']}")
    print()

    print("Найденное количество студентов = ", colvo)

    print()
    save_to_excel(rez_spisok)
    save_to_csv(students, rez_spisok)
    save_to_word(students, rez_spisok)
    save_to_pdf(students)
    diagram_student(students)

    csv_filename = "Height of Male and Female by Country 2022.csv"
    print()
    male, female = calculate(csv_filename)
    print(f"Средний рост мужчин: {male:.2f} см")
    print(f"Средний рост женщин: {female:.2f} см")

    print()
    male, female = calculate_pandas(csv_filename)
    print(f"Средний рост мужчин: {male:.2f} см")
    print(f"Средний рост женщин: {female:.2f} см")

    print()
    filtered_countries = filter_countries(csv_filename)
    print("Страны, в которых средний рост мужчин 175-179 см:")
    print(f"{'Country Name':>33} {'Male Height in Cm':>15}")
    for country, height in filtered_countries:
        print(f"{country:>33} {height:>17.2f}")

    print()
    print("Страны, в которых средний рост мужчин 175-179 см:")
    filtered_countries_df = filter_countries_pandas(csv_filename)
    print(filtered_countries_df.to_string(index=False))

    print()
    shortest_male, shortest_female = find_shortest(csv_filename)
    print(f"Страна с самыми низкими мужчинами: {shortest_male}")
    print(f"Страна с самыми низкими женщинами: {shortest_female}")

    print()
    shortest_male_country, shortest_female_country = find_shortest_pandas(csv_filename)
    print("Страны с самыми низкими мужчинами:")
    print(shortest_male_country.to_string(index=False))
    print("\nСтраны с самыми низкими женщинами:")
    print(shortest_female_country.to_string(index=False))
