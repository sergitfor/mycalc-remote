import sys

import pytest
from mycalc.mycalc_funcs.mycalc_validate import validate

def test_validate_typeerror1():
    "Тест валидации строки"
    with pytest.raises(TypeError, match = "Аргументы должны быть числами!"):
        validate("a")

def test_validate_typeerror2():
    "Тест валидации списка"
    with pytest.raises(TypeError, match = "Аргументы должны быть числами!"):
        validate([1, 2, 3])

def test_validate_typeerror3():
    "Тест валидации словаря"
    with pytest.raises(TypeError, match = "Аргументы должны быть числами!"):
        validate({1: True})

def test_validate_typeerror4():
    "Тест валидации кортежа"
    with pytest.raises(TypeError, match = "Аргументы должны быть числами!"):
        validate((0, False))

def test_validate_typeerror5():
    "Тест валидации множества"
    with pytest.raises(TypeError, match = "Аргументы должны быть числами!"):
        validate({1, 2, 3})

def test_validate_typeerror6():
    "Тест валидации булева значения"
    with pytest.raises(TypeError, match = "Аргументы должны быть числами!"):
        validate(True)

def test_validate_typeerror7():
    "Тест валидации целого числа"
    assert validate(5) == 5

def test_validate_typeerror8():
    "Тест валидации вещественного числа"
    assert validate(7.5) == 7.5

