from docx import Document
import pandas as pd


def lab5(m1, m2, r1, r2, r3):
    if r1 == 0 or r2 == 0 or r3 == 0:
        print('Ошибка: деление на ноль. Пожалуйста, введите другие значения.')
        exit()
    y = 6.7*(10**(-11))
    F1 = (y*m1*m2)/r1
    F2 = (y*m1*m2)/r2
    F3 = (y*m1*m2)/r3
    return ({"расстояние": f"{r1}", "сила притяжения": f"{F1}"}, {"расстояние": f"{r2}", "сила притяжения": f"{F2}"}, {"расстояние": f"{r3}", "сила притяжения": f"{F3}"},)


def save_to_exel(results, file_name):
    '''
    Сохраняет результаты в Excel
    :param results: список с результатами
    :param file_name: имя файла Excel
    '''
    df = pd.DataFrame(results)
    df.to_excel(file_name, index = False)
    print(f'Данные сохранены в Excel: {file_name}')

def save_to_word(results, calc_time, file_name):
    '''
    Сохраняет результаты в Word
    :param results: список с результатами
    :param cal_time: время выполнения программы
    :param file_name: имя файла Word
    '''
    doc = Document()
    doc.add_heading('Результаты расчёта', level=1)
    doc.add_paragraph(f'Время выполнения программы: {calc_time:.5f} секунд')
    table = doc.add_table(rows=1, cols=2)
    table.style = 'Table Grid'
    table.rows[0].cells[0].text = 'Расстояние между телами'
    table.rows[0].cells[1].text = 'Сила притяжения'

    c = 0
    for result in results:
        c += 1
        row_cells = table.add_row().cells
        row_cells[0].text = str(result['расстояние'])
        row_cells[1].text = f"{float(result['сила притяжения']):.10f}"
        print(f'Сила притяжения при {c} расстоянии: {float(result['сила притяжения']):.10f}')

    print(f"\nВремя выполнения программы: {calc_time:.5f} секунд")
    doc.save(file_name)
    print(f'Данные сохранены в Word: {file_name}')



