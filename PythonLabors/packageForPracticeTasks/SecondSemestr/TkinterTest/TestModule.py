from tkinter import *
from openpyxl import Workbook, load_workbook
import os
from datetime import datetime


class ZastavkaFrame(Frame):
    """
    Класс реализующий стартовый экран (заставку) приложения с информацией об авторе,
    учебном заведении и теме работы. Предоставляет кнопку для начала теста.

    Атрибуты:
        master: родительский виджет.
        start_callback: функция обратного вызова, вызываемая при нажатии кнопки "Начать тест".
    """
    def __init__(self, master, start_callback):
        """
        Инициализация стартового экрана.
        """
        super().__init__(master)
        self.grid()
        self.start_callback = start_callback
        self.create_widgets()

    def create_widgets(self):
        """
        Создает и размещает все графические элементы интерфейса на фрейме:
        - Текст с информацией об учебном заведении
        - Название темы работы
        - Информацию об авторе и проверяющем
        - Кнопку для начала теста
        """
        text = (
            "                 МИНИСТЕРСТВО ЦИФРОВОГО РАЗВИТИЯ, СВЯЗИ\n"
            "          И МАССОВЫХ КОММУНИКАЦИЙ РОССИЙСКОЙ ФЕДЕРАЦИИ\n"
            "   Ордена Трудового Красного Знамени федеральное государственное \n"
            "      Бюджетное образовательное учреждение высшего образования\n"
            "МОСКОВСКИЙ ТЕХНИЧЕСКИЙ УНИВЕРСИТЕТ СВЯЗИ И ИНФОРМАТИКИ\n"
        )
        Label(self, text=text, justify=LEFT).grid(row=0, column=0, padx=10, pady=10)

        Label(self,
              text='Тестовая программа на тему "Визуализация данных в Python.\nОсновы работы с интерактивной библиотекой Altair"',
              font=("Arial", 14)).grid(row=1, column=0, pady=10)
        Label(self, text=f"Выполнила: Петрова Кристина\nПроверил: Гуриков С.Р.").grid(row=2, column=0, pady=5)

        Button(self, text="Начать тест", command=self.start_callback).grid(row=3, column=0, pady=15)


class CheckQuestionFrame(Frame):
    """
    Класс реализующий фрейм с вопросом и вариантами ответов в виде чекбоксов.
    Осуществляет проверку правильности ответа и переход к следующему вопросу.

    Атрибуты:
        master: родительский виджет.
        on_next_callback: функция обратного вызова для перехода к следующему вопросу.
        question_index: номер текущего вопроса.
        user_name: имя пользователя, проходящего тест.
    """
    def __init__(self, master, on_next_callback, question_index, user_name):
        '''
        Инициализация фрейма с вопросом.
        '''
        super().__init__(master)
        self.grid()
        self.on_next_callback = on_next_callback
        self.question_index = question_index
        self.user_name = user_name
        self.create_widgets()

    def proverka(self):
        '''
        Проверяет правильность выбранных ответов:
        - Правильными считаются отмеченные transform_filter() и transform_aggregate()
        - Неправильными - отмеченные encode() и mark_point()

        Выводит результат проверки в текстовое поле и вызывает
        переход к следующему вопросу.
        '''
        correct = self.otvet1.get() and self.otvet2.get() and not self.otvet3.get() and not self.otvet4.get()
        result = "Вы ответили правильно" if correct else "Вы ответили неправильно"
        self.textbox2.delete("1.0", END)
        self.textbox2.insert("1.0", result)
        self.after(1500, lambda: self.load_next(correct))

    def load_next(self, is_correct):
        """
        Обрабатывает переход к следующему вопросу.

        Аргументы:
            is_correct: флаг правильности ответа на текущий вопрос.
        """
        self.destroy()
        self.on_next_callback(is_correct)

    def create_widgets(self):
        """
        Создает и размещает все элементы интерфейса:
        - Информацию о пользователе и номере вопроса
        - Текст вопроса
        - Варианты ответов (чекбоксы)
        - Текстовое поле для вывода результата
        - Кнопку подтверждения ответа
        """
        Label(self, text=f"Пользователь: {self.user_name}").grid(row=0, column=0, sticky=W, pady=5)
        Label(self, text=f"Вопрос {self.question_index + 1}:").grid(row=1, column=0, sticky=W)
        Label(self, text="Какие из перечисленных методов Altair используются для трансформации данных?\n(выберите несколько вариантов)").grid(row=2, column=0, sticky=W)

        self.otvet1 = BooleanVar()
        self.otvet2 = BooleanVar()
        self.otvet3 = BooleanVar()
        self.otvet4 = BooleanVar()

        Checkbutton(self, text="transform_filter()", variable=self.otvet1).grid(row=3, column=0, sticky=W)
        Checkbutton(self, text="transform_aggregate()", variable=self.otvet2).grid(row=4, column=0, sticky=W)
        Checkbutton(self, text="encode()", variable=self.otvet3).grid(row=5, column=0, sticky=W)
        Checkbutton(self, text="mark_point()", variable=self.otvet4).grid(row=6, column=0, sticky=W)

        self.textbox2 = Text(self, width=40, height=3)
        self.textbox2.grid(row=7, column=0, pady=5)

        Button(self, text="Ok", command=self.proverka, width=10, height=2).grid(row=8, column=0, pady=5)


class RadioQuestionFrame(Frame):
    """
    Класс реализующий фрейм с вопросом и вариантами ответов в виде радиокнопок.
    Осуществляет проверку правильности выбранного ответа и переход к следующему вопросу.

    Атрибуты:
        master: Родительский виджет.
        on_next_callback: функция обратного вызова для перехода к следующему вопросу.
        question_index: номер текущего вопроса (0-based индекс).
        user_name: имя пользователя, проходящего тест.
        otvet: переменная для хранения выбранного варианта ответа.
    """
    def __init__(self, master, on_next_callback, question_index, user_name):
        """
        Инициализация фрейма с вопросом и радиокнопками.
        """
        super().__init__(master)
        self.grid()
        self.on_next_callback = on_next_callback
        self.question_index = question_index
        self.user_name = user_name
        self.create_widgets()

    def proverka(self):
        """
        Проверяет правильность выбранного ответа:
        - Правильным считается ответ: "Группировка данных по среднему значению по указанному полю"

        Выводит результат проверки в текстовое поле и вызывает
        переход к следующему вопросу.
        """
        answer = self.otvet.get()
        correct = answer == "Группировка данных по среднему значению по указанному полю"
        result = "Вы ответили правильно" if correct else "Вы ответили неправильно"
        self.textbox2.delete("1.0", END)
        self.textbox2.insert("1.0", result)
        self.after(1500, lambda: self.load_next(correct))

    def load_next(self, is_correct):
        """
        Обрабатывает переход к следующему вопросу.
        """
        self.destroy()
        self.on_next_callback(is_correct)

    def create_widgets(self):
        """
        Создает и размещает все элементы интерфейса:
        - Информацию о пользователе и номере вопроса
        - Текст вопроса
        - Варианты ответов (радиокнопки)
        - Текстовое поле для вывода результата
        - Кнопку подтверждения ответа
        """
        Label(self, text=f"Пользователь: {self.user_name}").grid(row=0, column=0, sticky=W, pady=5)
        Label(self, text=f"Вопрос {self.question_index + 1}:").grid(row=1, column=0, sticky=W)
        Label(self, text="Что означает параметр aggregate='mean' при кодировании данных в Altair?\n(выберите один вариант ответа)").grid(row=2, column=0, sticky=W)

        self.otvet = StringVar(value="")

        options = [
            "Группировка данных по среднему значению по указанному полю",
            "Отображение всех значений без изменений",
            "Фильтрация данных по среднему значению",
            "Сортировка данных по возрастанию"
        ]

        for i, option in enumerate(options):
            Radiobutton(self, text=option, variable=self.otvet,
                        value=option).grid(row=3 + i, column=0, sticky=W, padx=10)

        self.textbox2 = Text(self, width=40, height=3)
        self.textbox2.grid(row=7, column=0, pady=5)

        Button(self, text="Ok", command=self.proverka, width=10, height=2).grid(row=8, column=0, pady=5)


class TextBoxFrame(Frame):
    """
    Класс реализующий фрейм с текстовым вопросом, где пользователь должен ввести ответ вручную.
    Осуществляет проверку правильности введенного ответа и переход к следующему вопросу.

    Атрибуты:
        master: родительский виджет.
        on_next_callback: функция обратного вызова для перехода к следующему вопросу.
        question_index: номер текущего вопроса (0-based индекс).
        user_name: имя пользователя, проходящего тест.
        answer_entry: поле для ввода текстового ответа.
        textbox2: текстовое поле для вывода результата проверки.
    """
    def __init__(self, master, on_next_callback, question_index, user_name):
        """
        Инициализация фрейма с текстовым вопросом.
        """
        super().__init__(master)
        self.grid()
        self.on_next_callback = on_next_callback
        self.question_index = question_index
        self.user_name = user_name
        self.create_widgets()

    def proverka(self):
        """
        Проверяет правильность введенного пользователем ответа:
        - Приводит ответ к нижнему регистру и удаляет лишние пробелы
        - Сравнивает с эталонными вариантами ответов
        - Считает ответ правильным, если он содержит одну из эталонных фраз

        Выводит результат проверки в текстовое поле и вызывает
        переход к следующему вопросу.
        """
        user_input = self.answer_entry.get().strip().lower()
        correct_answers = ["Фасетирование — это метод разбиения данных на подмножества и построения для каждого подмножества отдельного графика в одной композиции", "Фасетирование – это представление данных в виде нескольких графиков, разбитых по категориям."]
        correct = any(ans in user_input for ans in correct_answers)

        result = "Вы ответили правильно" if correct else "Вы ответили неправильно"
        self.textbox2.delete("1.0", END)
        self.textbox2.insert("1.0", result)
        self.after(1500, lambda: self.load_next(correct))

    def load_next(self, is_correct):
        """
        Обрабатывает переход к следующему вопросу.
        """
        self.destroy()
        self.on_next_callback(is_correct)

    def create_widgets(self):
        """
        Создает и размещает все элементы интерфейса:
        - Информацию о пользователе и номере вопроса
        - Текст вопроса
        - Поле для ввода текстового ответа
        - Текстовое поле для вывода результата
        - Кнопку подтверждения ответа
        """
        Label(self, text=f"Пользователь: {self.user_name}").grid(row=0, column=0, sticky=W, pady=5)
        Label(self, text=f"Вопрос {self.question_index + 1}:").grid(row=1, column=0, sticky=W)
        Label(self, text="Что такое фасетирование (faceting) в Altair и для чего оно используется при\nвизуализации данных? (введите свой ответ)").grid(row=2,
                                                                                                                  column=0,
                                                                                                                  sticky=W)

        self.answer_entry = Entry(self, width=40)
        self.answer_entry.grid(row=3, column=0, pady=5)

        self.textbox2 = Text(self, width=40, height=3)
        self.textbox2.grid(row=4, column=0, pady=5)

        Button(self, text="Ok", command=self.proverka, width=10, height=2).grid(row=5, column=0, pady=5)


class ItogFrame(Frame):
    """
    Класс реализующий заключительный фрейм теста, отображающий итоговые результаты.
    Показывает количество правильных ответов, процент успешного выполнения
    и предоставляет кнопку для выхода из приложения.

    Атрибуты:
        master: родительский виджет.
        root: главное окно приложения (для возможности его закрытия).
        correct: количество правильных ответов.
        total: общее количество вопросов в тесте.
    """
    def __init__(self, master, root, correct, total):
        """
        Инициализация итогового фрейма.
        """
        super().__init__(master)
        self.root = root
        self.grid()
        percent = round(100 * correct / total)
        Label(self, text="Тест завершен", font=("Arial", 16)).grid(row=0, column=0, pady=10)
        Label(self, text=f"Правильных ответов: {correct} из {total}").grid(row=1, column=0, pady=5)
        Label(self, text=f"Результат: {percent}%").grid(row=2, column=0, pady=5)
        Button(self, text="Выход", command=self.quit_app).grid(row=3, column=0, pady=10)

    def quit_app(self):
        """
        Завершает работу приложения, закрывая главное окно.
        Вызывается при нажатии кнопки "Выход".
        """
        self.root.destroy()


class Final:
    """
    Основной класс приложения, управляющий процессом тестирования.
    Отвечает за:
    - Отображение стартового экрана
    - Последовательную загрузку вопросов разных типов
    - Подсчет правильных ответов
    - Сохранение результатов в Excel-файл
    - Отображение итоговых результатов

    Атрибуты:
        root: главное окно приложения
        user_name: имя пользователя, проходящего тест
        question_index: текущий индекс вопроса
        correct_answers: количество правильных ответов
        question_frames: список классов фреймов с вопросами
        total_questions: общее количество вопросов
        intro: стартовый экран-заставка
    """
    def __init__(self, root, user_name):
        """
        Инициализация тестового приложения.
        """
        self.root = root
        self.user_name = user_name
        self.root.title(f"Тестирование - {user_name}")
        self.question_index = 0
        self.correct_answers = 0
        self.question_frames = [CheckQuestionFrame, RadioQuestionFrame, TextBoxFrame]
        self.total_questions = len(self.question_frames)
        self.intro = ZastavkaFrame(self.root, self.start_test)

    def start_test(self):
        """
        Начинает тестирование после закрытия стартового экрана.
        Уничтожает заставку и загружает первый вопрос.
        """
        self.intro.destroy()
        self.load_question()

    def load_question(self, was_correct=False):
        """
        Загружает следующий вопрос или завершает тест.
        """
        if self.question_index > 0 and was_correct:
            self.correct_answers += 1

        if self.question_index < self.total_questions:
            frame_class = self.question_frames[self.question_index]
            self.frame = frame_class(self.root, self.load_question,
                                     self.question_index, self.user_name)
            self.question_index += 1
        else:
            self.save_to_excel()
            self.frame = ItogFrame(self.root, self.root, self.correct_answers, self.total_questions)

    def save_to_excel(self):
        """
        Сохраняет результаты тестирования в Excel-файл 'test_results.xlsx'.
        Если файл существует - добавляет новую строку с результатами.
        Если файла нет - создает новый с заголовками.
        """
        filename = "test_results.xlsx"
        file_exists = os.path.exists(filename)

        if file_exists:
            wb = load_workbook(filename)
            ws = wb.active
        else:
            wb = Workbook()
            ws = wb.active
            ws.append(['Дата и время', 'Правильных ответов', 'Всего вопросов', 'Процент'])

        now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        percent = round(100 * self.correct_answers / self.total_questions)
        ws.append([now, self.correct_answers, self.total_questions, f"{percent}%"])
        wb.save(filename)
        print(f"Результаты сохранены в файл {filename}")


def show_auth():
    """
    Функция создает и отображает окно авторизации пользователя.
    Запрашивает имя и фамилию пользователя, после корректного ввода
    запускает основное тестовое приложение.

    Окно авторизации содержит:
    - Поля ввода для имени и фамилии
    - Кнопку подтверждения
    - Валидацию на пустые значения

    После успешной авторизации:
    - Закрывает окно авторизации
    - Создает главное окно приложения
    - Инициализирует и запускает тестирование
    """
    auth_root = Tk()
    auth_root.title("Окно авторизации")
    auth_root.geometry("280x100")

    name_entry = Entry(auth_root)
    surname_entry = Entry(auth_root)

    Label(auth_root, text="Имя:").grid(row=0, column=0, sticky='e')
    name_entry.grid(row=0, column=1)

    Label(auth_root, text="Фамилия:").grid(row=1, column=0, sticky='e')
    surname_entry.grid(row=1, column=1)

    def submit():
        """
        Обработчик нажатия кнопки подтверждения.
        Проверяет введенные данные и запускает тестирование.
        """
        name = name_entry.get()
        surname = surname_entry.get()
        if name and surname:
            auth_root.destroy()
            main_root = Tk()
            app = Final(main_root, f"{name} {surname}")  # Передаем имя
            app.start_test()

    Button(auth_root, text="Отправить", command=submit).grid(row=2, column=0, columnspan=2, pady=10)

    auth_root.mainloop()

def show_zastavka():
    """
    Функция для отображения стартового экрана (титульного листа) приложения.
    Создает главное окно с заставкой и кнопкой начала тестирования.
    После нажатия кнопки закрывает текущее окно и открывает окно авторизации.

    Окно содержит:
    - Информацию об учебном заведении
    - Название темы работы
    - Данные об авторе и проверяющем
    - Кнопку "Начать тест"
    """
    root = Tk()
    root.title("Титульный лист")
    root.geometry("550x300")

    def start_test():
        """
        Callback-функция, вызываемая при нажатии кнопки "Начать тест".
        Закрывает окно заставки и открывает окно авторизации.
        """
        root.destroy()
        show_auth()

    app = ZastavkaFrame(root, start_test)
    root.mainloop()

show_zastavka()


def show_test():
    """
    Функция для запуска основного тестирования.
    Создает главное окно приложения с тестовыми вопросами.

    Окно содержит:
    - Последовательность вопросов разных типов
    - Возможность ввода ответов
    - Подсчет результатов
    - Итоговую статистику
    """
    root = Tk()
    root.title("Тестирование")
    root.geometry("500x400")

    app = Final(root)

    root.mainloop()
