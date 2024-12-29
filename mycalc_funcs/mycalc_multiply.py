from typing import Union

numbvalue = Union[int, float]


def multiply(x: numbvalue, y: numbvalue) -> numbvalue:
    """ Функция умножения двух чисел """
    return x * y

print(multiply(3,7))