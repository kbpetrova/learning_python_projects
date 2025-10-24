from packageForPracticeTasks.SecondSemestr.PracticalTask4.lab4module  import *

n = int (input ("Введите количество строк: "))
m = int (input ("Введите количество столбцов: "))

matrica = generate(n, m)
print ("Сгенерированная матрица:")
print_matr(matrica)

print()

column_index = int(input("Введите индекс столбца для вычисления суммы и произведения элементов: "))
result_sum, result_product = sum_and_product(matrica, column_index)
print(f"Сумма элементов столбца {column_index}: {result_sum}")
print(f"Произведение элементов столбца {column_index}: {result_product}")

print()

result_mas = new_mas(matrica, result_sum)
print(f"Элементы матрицы, меньшие чем сумма: {result_mas}")

save_to_file("matrix_output.txt", matrica, result_sum, result_product, result_mas)
print("\nРезультаты сохранены в 'matrix_output.txt'.")

save_to_binary("matrix_data.bin", matrica, result_sum, result_product, result_mas)
loaded_matrix, loaded_sum, loaded_product, loaded_new = load_from_binary("matrix_data.bin")

print("\nЗагруженные данные из бинарного файла:")
print("Исходная матрица:")
for row in loaded_matrix:
    print(row)
print("\nСумма столбца:", loaded_sum)
print("Произведение столбца:", loaded_product)
print("Новый массив (элементы < суммы):", end=" ")
if isinstance(loaded_new[0], list):
    flat_list = [item for sublist in loaded_new for item in sublist]
    print(flat_list)
else:
    print(loaded_new)

save_to_shelve("matrix_shelve", matrica, result_sum, result_product, result_mas)
loaded_matrix, loaded_sum, loaded_product, loaded_new = load_from_shelve("matrix_shelve")

print("\nЗагруженные данные из shelve:")
print("Исходная матрица:")
for row in loaded_matrix:
    print(row)
print("\nСумма столбца:", loaded_sum)
print("Произведение столбца:", loaded_product)
if loaded_new and isinstance(loaded_new[0], list):  # Если вложенный список
    elements = ", ".join(str(item) for sublist in loaded_new for item in sublist)
else:
    elements = ", ".join(map(str, loaded_new))
print(f"Новый массив (элементы < суммы): [{elements}]")

save_to_excel("matrix_results.xlsx", matrica, result_sum, result_product, result_mas)
print("\nРезультаты сохранены в 'matrix_results.xlsx'.")
