from packageForPracticeTasks.SecondSemestr.PracticalTask6.lab6module  import *

num_students = int(input("Введите количество студентов: "))
subjects = ["Математика", "Физика", "Информатика", "Химия"]

students = generate_students(num_students, subjects)

print("Список студентов и их оценок:")
headers = ["№", "Фамилия"] + subjects
rows = [[i+1, s[0]] + list(s[1].values()) for i, s in enumerate(students)]
print(tabulate(rows, headers=headers, tablefmt="grid"))

subject_num = int(input(f"\nВведите номер предмета (0-{len(subjects)-1}): "))
sum_grades, product_grades = calculate_column_stats(students, subjects, subject_num)

print(f"\nСтатистика по предмету '{subjects[subject_num]}':")
print(f"Сумма всех оценок: {sum_grades}")
print(f"Произведение всех оценок: {product_grades}")

filtered_students = filter_students_by_total(students, sum_grades)
print(f"\nСтуденты с суммой всех оценок меньше {sum_grades}:")
if filtered_students:
    filtered_rows = []
    for i, student in enumerate(filtered_students):
        row = [i+1, student[0]] + list(student[1].values()) + [sum(student[1].values())]
        filtered_rows.append(row)
    print(tabulate(filtered_rows, headers=headers, tablefmt="grid"))
else:
    print("Таких студентов нет")