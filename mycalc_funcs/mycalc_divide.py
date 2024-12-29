from typing import Union

numbvalue = Union[int, float]


def divide(x: numbvalue, y: numbvalue) -> numbvalue:
    """ Функция деления двух чисел """
    try:
        return x / y
    except ZeroDivisionError:
        print(" Деление на ноль")

#print(divide(14,7))