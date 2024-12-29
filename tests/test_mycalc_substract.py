import sys

import pytest
from mycalc.mycalc_funcs.mycalc_substract import substract


@pytest.mark.parametrize("x_int, y_int, ans_int",
                         [(3, 7, -4), (3, -7, 10),
                          (-3, 7, -10), (-3, -7, 4)],
                         ids=["pos_int-pos_int", "pos_int-neg_int",
                              "neg_int-pos_int", "neg_int-neg_int"])

def test_substract_int(x_int, y_int, ans_int):
    "Тест для проверки результатов вычитания целых чисел"
    assert substract(x_int, y_int) == ans_int


@pytest.mark.parametrize("x_int, y_float, ans_float",
                         [(3, 7.5, -4.5), (3, -7.5, 10.5),
                          (-3, 7.5, -10.5), (-3, -7.5, 4.5)],
                         ids=["pos_int-pos_float", "pos_int-neg_float",
                              "neg_int-pos_float", "neg_int-neg_float"])

def test_substract_int_float(x_int, y_float, ans_float):
    "Тест для проверки результатов вычитания целого и вещественного числа"
    assert substract(x_int, y_float) == ans_float


@pytest.mark.parametrize("x_float, y_int, ans_float",
                         [(3.5, 7, -3.5), (3.5, -7, 10.5),
                          (-3.5, 7, -10.5), (-3.5, -7, 3.5)],
                         ids=["pos_float-pos_int", "pos_float-neg_int",
                              "neg_float-pos_int", "neg_float-neg_int"])

def test_substract_float_int(x_float, y_int, ans_float):
    "Тест для проверки результатов вычитания вещественного и целого числа"
    assert substract(x_float, y_int) == ans_float


@pytest.mark.parametrize("x_float, y_float, ans_float",
                         [(3.0, 7.5, -4.5), (3.0, -7.5, 10.5),
                          (-3.0, 7.5, -10.5), (-3.0, -7.5, 4.5)],
                         ids=["pos_float-pos_float", "pos_float-neg_float",
                              "neg_float-pos_float", "neg_float-neg_float"])

def test_substract_float(x_float, y_float, ans_float):
    "Тест для проверки результатов вычитания вещественных чисел"
    assert substract(x_float, y_float) == ans_float

def test_substract_null1():
    "Тест для проверки результатов вычитания ненулевого и нулевого значений"
    assert substract(10, 0) == 10

def test_substract_null2():
    "Тест для проверки результатов вычитания нулевого и ненулевого значений"
    assert substract(0, 10) == -10

def test_substract_null3():
    "Тест для проверки результатов вычитания нулевых значений"
    assert substract(0, 0) == 0
