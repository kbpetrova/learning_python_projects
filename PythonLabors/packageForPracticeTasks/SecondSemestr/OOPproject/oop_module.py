from datetime import datetime

class Grajdanin():
    vozr = 0
    tdate = datetime.now().year

    def __init__(self, name, date):
        self.name = name
        self.date = date

    def vozrast(self):
        self.vozr = self.tdate - self.date
        
    def info(self):
        print("\nСоздан класс 'Гражданин'.")
        print(f"Фамилия и имя: {self.name}. Возраст: {self.vozr}.")
        
        
class Student(Grajdanin):
    tdate = datetime.now().year
    
    def __init__(self, name, date, fakultet, kurs):
        super().__init__(name, date)
        self.fakultet = fakultet
        self.kurs = kurs
        
    def info(self):
        Grajdanin.vozrast(self)
        Grajdanin.info(self)
        print("Создан класс 'Студент'.")
        print(f"Факультет: {self.fakultet}. Курс: {self.kurs}.")
        
        
class Rabochiy(Grajdanin):
    tdate = datetime.now().year

    def __init__(self, name, date, doljnost, staj):
        super().__init__(name, date)
        self.doljnost = doljnost
        self.staj = staj

    def info(self):
        Grajdanin.vozrast(self)
        Grajdanin.info(self)
        print("Создан класс 'Рабочий'.")
        print(f"Рабочая должность: {self.doljnost}. Стаж работы: {self.staj}.")


class Pensioner(Grajdanin):
    tdate = datetime.now().year

    def __init__(self, name, date, pensia):
        super().__init__(name, date)
        self.pensia = pensia

    def info(self):
        Grajdanin.vozrast(self)
        Grajdanin.info(self)
        print("Создан класс 'Пенсионер'.")
        print(f"Размер пенсии: {self.pensia} рублей.")
