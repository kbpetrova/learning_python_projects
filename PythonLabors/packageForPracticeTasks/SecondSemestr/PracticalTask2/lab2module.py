import sqlite3
import openpyxl


def create_db():
    '''
    Функция записи данных в БД.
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
    Функция, получающая данные о студентах из БД.
    :return: список студентов с их оценками.
    '''
    connection = sqlite3.connect("students.db")
    cursor = connection.cursor()
    cursor.execute("SELECT name, math, physics FROM students")
    students = [{"name": row[0], "math": row[1], "physics": row[2]} for row in cursor.fetchall()]
    connection.close()
    return students

def find(students):
    '''
    Функция, находящая студентов с оценками, сумма которых делится на 3 или 4.
    :param students: список студентов с их оценками.
    :return: список, удовлетворяющий условию, и количество студентов, подошедших по условию.
    '''
    rez_spisok = []
    for student in students:
        student["score"] = student["math"] + student["physics"]
        if (student["score"] % 3 == 0) or (student["score"] % 4 == 0):
            rez_spisok.append(student)
    students_count = len(rez_spisok)
    return rez_spisok, students_count

def save_to_excel(rez_spisok):
    '''
    Функция записи результатов в Excel.
    :param rez_spisok: результирующий список студентов.
    '''
    workbook = openpyxl.Workbook()
    sheet = workbook.active
    sheet.title = "Подходящие студенты"
    sheet.append(["Студент", "Оценки"])
    for student in rez_spisok:
        sheet.append([student["name"], student["math"], student["physics"]])
    workbook.save("spisok.xlsx")
    print("Результаты сохранены в файл Excel")

def output_results():
    '''
    Функция вывода всех результатовф
    '''
    create_db()
    students = get_students_from_db()
    print("Список студентов в базе данных:")
    for student in students:
        print(f"{student['name']} - Математика: {student['math']}, Физика: {student['physics']}")

    rez_spisok, count_students = find(students)

    print()
    print("Результирующий список студентов:")
    for student in rez_spisok:
        print(f"{student['name']} - Математика: {student['math']}, Физика: {student['physics']}")
    print(f"\nКоличество студентов, оценки которых удовлетворяют условию: {count_students}.")
    print()
    save_to_excel(rez_spisok)