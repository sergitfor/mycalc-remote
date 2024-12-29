from typing import Union

numbvalue = Union[int, float]

def substract(x: numbvalue, y: numbvalue) -> numbvalue:
    """ Функция вычитания двух чисел """
    return x - y

#print(substract(7,3))