from packageForPracticeTasks.FirstSemestr.PracticalTask5 import lab5module
import time

try:
    M1 = float(input('Введите массу тела 1 - '))
    M2 = float(input('Введите массу тела 2 - '))
    R1 = float(input('Введите расстояние 1 - '))
    R2 = float(input('Введите расстояние 2 - '))
    R3 = float(input('Введите расстояние 3 - '))
    print()
except ValueError:
    print('Введен неверный тип данных. Пожалуйста, попробуйте еще раз.')
    exit()


start_time = time.time()
res = lab5module.lab5(M1, M2, R1, R2, R3)
for i in res:
    print(i)
end_time = time.time()
calc_time = end_time - start_time

lab5module.save_to_exel(res, "lab5_res.xlsx")
lab5module.save_to_word(res, calc_time, "lab5_res.docx")

print(res)
print(calc_time)