import sys

import pytest
from mycalc.mycalc_funcs.mycalc_multiply import multiply


@pytest.mark.parametrize("x_int, y_int, ans_int",
                         [(3, 7, 21), (3, -7, -21),
                          (-3, 7, -21), (-3, -7, 21)],
                         ids=["pos_int-pos_int", "pos_int-neg_int",
                              "neg_int-pos_int", "neg_int-neg_int"])

def test_multiply_int(x_int, y_int, ans_int):
    "Тест для проверки результатов умножения целых чисел"
    assert multiply(x_int, y_int) == ans_int


@pytest.mark.parametrize("x_int, y_float, ans_float",
                         [(3, 7.5, 22.5), (3, -7.5, -22.5),
                          (-3, 7.5, -22.5), (-3, -7.5, 22.5)],
                         ids=["pos_int-pos_float", "pos_int-neg_float",
                              "neg_int-pos_float", "neg_int-neg_float"])

def test_multiply_int_float(x_int, y_float, ans_float):
    "Тест для проверки результатов умножения целого и вещественного числа"
    assert multiply(x_int, y_float) == ans_float


@pytest.mark.parametrize("x_float, y_int, ans_float",
                         [(3.5, 7, 24.5), (3.5, -7, -24.5),
                          (-3.5, 7, -24.5), (-3.5, -7, 24.5)],
                         ids=["pos_float-pos_int", "pos_float-neg_int",
                              "neg_float-pos_int", "neg_float-neg_int"])

def test_multiply_float_int(x_float, y_int, ans_float):
    "Тест для проверки результатов умножения вещественного и целого числа"
    assert multiply(x_float, y_int) == ans_float


@pytest.mark.parametrize("x_float, y_float, ans_float",
                         [(3.0, 7.5, 22.5), (3.0, -7.5, -22.5),
                          (-3.0, 7.5, -22.5), (-3.0, -7.5, 22.5)],
                         ids=["pos_float-pos_float", "pos_float-neg_float",
                              "neg_float-pos_float", "neg_float-neg_float"])

def test_multiply_float(x_float, y_float, ans_float):
    "Тест для проверки результатов умножения вещественных чисел"
    assert multiply(x_float, y_float) == ans_float

def test_multiply_null1():
    "Тест для проверки результатов умножения ненулевого и нулевого значений"
    assert multiply(10, 0) == 0

def test_multiply_null2():
    "Тест для проверки результатов умножения нулевого и ненулевого значений"
    assert multiply(0, 10) == 0

def test_multiply_null3():
    "Тест для проверки результатов умножения нулевых значений"
    assert multiply(0, 0) == 0