num = None
while num != '0':
    print('Меню')
    print('1 - Работы за первый семестр')
    print('2 - Работы за второй семестр')
    n = input('Сделайте выбор: ')
    print()

    if n == '1':
        print('0 - Выйти')
        print('1 - Выполнить первую ЛР')
        print('2 - Выполнить вторую ЛР')
        print('3 - Выполнить третью ЛР')
        print('4 - Выполнить четвёртую ЛР')
        print('5 - Выполнить пятую ЛР')
        print('6 - Выполнить шестую ЛР')
        num = input('Сделайте выбор: ')
        print()
        if num == '0':
            print('Конец работы.')
            exit()
        elif num == '1':
            import packageForPracticeTasks.FirstSemestr.PracticalTask1.lab1
            exit()
        elif num == '2':
            import packageForPracticeTasks.FirstSemestr.PracticalTask2.lab2
            exit()
        elif num == '3':
            import packageForPracticeTasks.FirstSemestr.PracticalTask3.lab3
            exit()
        elif num == '4':
            import packageForPracticeTasks.FirstSemestr.PracticalTask4.lab4
            exit()
        elif num == '5':
            import packageForPracticeTasks.FirstSemestr.PracticalTask5.lab5
            exit()
        elif num == '6':
            import packageForPracticeTasks.FirstSemestr.PracticalTask6.lab6
            exit()
        else:
            print('Ошибка: нет такого варианта. Повторите попытку.')

    elif n == '2':
        print('0 - Выйти')
        print('1 - Выполнить первую ЛР')
        print('2 - Выполнить вторую ЛР')
        print('3 - Выполнить третью ЛР')
        print('4 - Выполнить четвёртую ЛР')
        print('5 - Выполнить пятую ЛР')
        print('6 - Выполнить шестую ЛР')
        print('7 - Выполнить работу по ООП')
        print('8 - Выполнить тестовую программу')
        num = input('Сделайте выбор: ')
        print()
        if num == '0':
            print('Конец работы.')
            exit()
        elif num == '1':
            import packageForPracticeTasks.SecondSemestr.PracticalTask1.lab1
            exit()
        elif num == '2':
            import packageForPracticeTasks.SecondSemestr.PracticalTask2.lab2
            exit()
        elif num == '3':
            import packageForPracticeTasks.SecondSemestr.PracticalTask3.lab3
            exit()
        elif num == '4':
            import packageForPracticeTasks.SecondSemestr.PracticalTask4.lab4
            exit()
        elif num == '5':
            import packageForPracticeTasks.SecondSemestr.PracticalTask5.lab5
            exit()
        elif num == '6':
            import packageForPracticeTasks.SecondSemestr.PracticalTask6.lab6
            exit()
        elif num == '7':
            import packageForPracticeTasks.SecondSemestr.OOPproject.oop_main
            exit()
        elif num == '8':
            import packageForPracticeTasks.SecondSemestr.TkinterTest.TestMain
            exit()
        else:
            print('Ошибка: нет такого варианта. Повторите попытку.')

    else:
         print('Ошибка: нет такого варианта. Повторите попытку.')
