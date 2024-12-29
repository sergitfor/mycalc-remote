import sys

import pytest
from mycalc.mycalc_funcs.mycalc_divide import divide


@pytest.mark.parametrize("x_int, y_int, ans_int",
                         [(21, 7, 3), (21, -7, -3),
                          (-21, 7, -3), (-21, -7, 3)],
                         ids=["pos_int-pos_int", "pos_int-neg_int",
                              "neg_int-pos_int", "neg_int-neg_int"])

def test_divide_int(x_int, y_int, ans_int):
    "Тест для проверки результатов деления целых чисел"
    assert divide(x_int, y_int) == ans_int


@pytest.mark.parametrize("x_int, y_float, ans_float",
                         [(15, 7.5, 2.0), (15, -7.5, -2.0),
                          (-15, 7.5, -2.0), (-15, -7.5, 2.0)],
                         ids=["pos_int-pos_float", "pos_int-neg_float",
                              "neg_int-pos_float", "neg_int-neg_float"])

def test_divide_int_float(x_int, y_float, ans_float):
    "Тест для проверки результатов деления целого и вещественного числа"
    assert divide(x_int, y_float) == ans_float


@pytest.mark.parametrize("x_float, y_int, ans_float",
                         [(22.5, 3, 7.5), (22.5, -3, -7.5),
                          (-22.5, 3, -7.5), (-22.5, -3, 7.5)],
                         ids=["pos_float-pos_int", "pos_float-neg_int",
                              "neg_float-pos_int", "neg_float-neg_int"])

def test_divide_float_int(x_float, y_int, ans_float):
    "Тест для проверки результатов деления вещественного и целого числа"
    assert divide(x_float, y_int) == ans_float


@pytest.mark.parametrize("x_float, y_float, ans_float",
                         [(22.5, 7.5, 3.0), (22.5, -7.5, -3.0),
                          (-22.5, 7.5, -3.0), (-22.5, -7.5, 3.0)],
                         ids=["pos_float-pos_float", "pos_float-neg_float",
                              "neg_float-pos_float", "neg_float-neg_float"])

def test_divide_float(x_float, y_float, ans_float):
    "Тест для проверки результатов деления вещественных чисел"
    assert divide(x_float, y_float) == ans_float

def test_divide_null1():
    "Тест для проверки результатов деления ненулевого и нулевого значений"
    assert divide(10, 0) == None

def test_divide_null2():
    "Тест для проверки результатов деления нулевого и ненулевого значений"
    assert divide(0, 10) == 0

def test_divide_null3():
    "Тест для проверки результатов деления нулевых значений"
    assert divide(0, 0) == None