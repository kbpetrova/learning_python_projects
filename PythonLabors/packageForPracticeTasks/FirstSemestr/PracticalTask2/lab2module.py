from math import *
def lab2(x, y):
    answer = (14*sin(x)+y**2)/(0.92*(cos(x))**3)
    ans = 'Вещественное а = ' + str(answer)
    k = 'Целая часть результата(неявно) К = ' + str(round(answer))
    l = 'Целая часть результата(явно) L = ' + str(int(answer))
    rouR = 'Округленное в большую сторону = ' + str(ceil(answer))
    rouF = 'Округленное в меньшую сторону = ' + str(floor(answer))
    pref = 'Значение альтернативы префикснoго инкремента ++К = ' + str(round(answer) + 1)
    exc = 'Вычисление значение постфиксного инкремента в Python некорректно относительно того же вычисления в Visual C++'
    return ans, k, l, rouR, rouF, pref, exc

