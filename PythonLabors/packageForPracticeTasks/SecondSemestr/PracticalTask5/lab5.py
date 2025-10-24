from packageForPracticeTasks.SecondSemestr.PracticalTask5.lab5module  import *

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

save_to_excel("matrix_results.xlsx", matrica, result_sum, result_product, result_mas)
print("\nРезультаты сохранены в 'matrix_results.xlsx'.")

save_to_word("matrix_results.docx", matrica, result_sum, result_product, result_mas)
print("\nРезультаты сохранены в 'matrix_results.docx'.")

save_to_sqlite("matrix_results.db", matrica, result_sum, result_product, result_mas)
print(f"\nРезультаты сохранены в базу данных 'matrix_results.db'.")