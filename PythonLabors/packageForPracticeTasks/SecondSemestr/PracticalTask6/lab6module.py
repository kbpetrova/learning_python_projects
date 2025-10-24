from tabulate import tabulate
import random

def print_students_matrix(matrix, headers):
    '''
    Выводит матрицу данных студентов в виде форматированной таблицы
    :param matrix: Матрица данных для вывода (список списков)
    :param headers: Заголовки столбцов таблицы (список строк)
    '''
    print(tabulate(matrix, headers=headers, tablefmt="grid"))

def generate_students(n, subjects):
    '''
    Генерирует список студентов со случайными фамилиями и оценками
    :param n: Количество студентов для генерации
    :param subjects: Список учебных предметов
    :return: Список студентов, где каждый студент представлен списком
    '''
    surnames = ["Белозерцев", "Петрова", "Коммунарский", "Самохин", "Смирнов",
                "Истошин", "Абалова", "Ефимов", "Колесников", "Демьянова"]
    students = []
    for _ in range(n):
        student = [random.choice(surnames)]
        grades = {subject: random.randint(1, 100) for subject in subjects}
        student.append(grades)
        students.append(student)
    return students

def calculate_column_stats(students, subjects, subject_idx):
    '''
    Вычисляет сумму и произведение оценок по выбранному предмету
    :param students: список студентов
    :param subjects: список предметов
    :param subject_idx: индекс предмета (0, 1, 2...)
    :return: (сумма оценок, произведение оценок)
    '''
    subject = subjects[subject_idx]
    sum_grades = 0
    product = 1
    for student in students:
        grade = student[1][subject]
        sum_grades += grade
        product *= grade
    return sum_grades, product

def filter_students_by_total(students, threshold):
    '''
    Фильтрует студентов с суммой оценок по всем предметам меньше threshold
    :param threshold: сумма оценок по предмету
    :return: список отфильтрованных студентов
    '''
    filtered = []
    for student in students:
        total_score = sum(student[1].values())
        if total_score < threshold:
            filtered.append(student)
    return filtered