from typing import Union

numbvalue = Union[int, float]

def add(x: numbvalue, y: numbvalue) -> numbvalue:
    """ Функция сложения двух чисел """
    return x + y

#print(add(3,7))