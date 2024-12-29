from typing import Union

numbvalue = Union[int, float]

def validate(value: numbvalue) -> numbvalue:
    """ Валидация аргументов """
    if type(value) is bool or not isinstance(value, (int, float)):
        raise TypeError("Аргументы должны быть числами!")
    return value
