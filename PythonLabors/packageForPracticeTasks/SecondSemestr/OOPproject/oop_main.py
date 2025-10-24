from packageForPracticeTasks.SecondSemestr.OOPproject.oop_module import *

itogspisok = []
n = int(input("Введите количество граждан: "))
tdate = datetime.now().year

for i in range(n):
    grajdanin = input("Кто вы? 1) Студент, 2) Рабочий, 3) Пенсионер. Ваш ответ: ")
    name1 = input("Введите вашу фамилию и имя: ")
    date1 = int(input("Введите ваш год рождения: "))
    spisok = [name1, tdate - date1]
    itogspisok.append(spisok)

    if grajdanin == "1":
        fakultet1 = input("Введите ваш факультет: ")
        kurs1 = input("Введите ваш курс обучения: ")
        stud = Student(name1, date1, fakultet1, kurs1)
        stud.info()
        print()

    if grajdanin == "2":
        doljnost1 = input("Введите вашу должность: ")
        staj1 = input("Введите ваш стаж работы: ")
        rab = Rabochiy(name1, date1, doljnost1, staj1)
        rab.info()
        print()

    if grajdanin == "3":
        pensia1 = input("Введите размер вашей пенсии (в рублях): ")
        pens = Pensioner(name1, date1, pensia1)
        pens.info()
        print()


print("Далее будут отобраны граждане, чей возраст совпадает с введённым.")
age = int(input("Введите возраст: "))
print("\nГраждане, удовлетворяющие заданному условию:")
counter = 0
for i in itogspisok:
    if i[1] == age:
        print(f"Фамилия Имя: {i[0]}. Возраст: {i[1]}.")
        counter += 1

if counter == 0:
    print("Нет граждан, удовлетворяющих условию.")