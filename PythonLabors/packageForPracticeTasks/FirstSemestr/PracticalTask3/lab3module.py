from math import *

def lab3(x, y, a):
    if (x > 0) and (y > 0):
        print('Tест 1 ветви')
        return y1(x, y, a)
    elif (0 <= x <= 3) and (y < 1):
        if a <= 0:
            print('Ошибка: аргумент логарифма меньше либо равен нулю. Пожалуйста, попробуйте ввести другие значения.')
            exit()
        else:
            print('Tест 2 ветви')
            return y2(x, y, a)
    else:
        print('Tест 3 ветви')
        return y3(x, y, a)

def y1(x, y, a):
    mini = (a + x**2)/y
    if (tan(x))**2 < mini:
        mini = (tan(x))**2
    if y**(exp(-1)) < mini:
        mini = y**(exp(-1))
    return 1 - ((y**(x+y))*mini)

def y2(x, y, a):
    maxi = x**(log10(a))
    if y**(log(a)) > maxi:
        maxi = y**(log(a))
    if (x + y) > maxi:
        maxi = (x + y)
    return maxi

def y3(x, y, a):
    return (a + (cos(sin(abs(x))))**a + y)