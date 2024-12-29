from typing import Union

numbvalue = Union[int, float]


class MyCalc:

    def __init__(self, x: numbvalue, y: numbvalue) -> numbvalue:
        """ Инициализация с валидацией аргументов """
        self.x = self.validate(x)
        self.y = self.validate(y)

    def validate(self, value: numbvalue) -> numbvalue:
        """ Валидация аргументов """
        if type(value) is bool or not isinstance(value, (int, float)):
            raise TypeError("Аргументы должны быть числами!")
        return value

    def add(self) -> numbvalue:
        """ Функция сложения двух чисел """
        return self.x + self.y

    def substract(self) -> numbvalue:
        """ Функция вычитания двух чисел """
        return self.x - self.y

    def multiply(self) -> numbvalue:
        """ Функция умножения двух чисел """
        return self.x * self.y

    def divide(self) -> numbvalue:
        """ Функция деления двух чисел """
        try:
            return self.x / self.y
        except ZeroDivisionError:
            print("Деление на ноль")


m = MyCalc(3, 27)

print("Результат функции сложения: " + f" {m.add()}")
print("Результат функции вычитания: " + f" {m.substract()}")
print("Результат функции умножения: " + f" {m.multiply()}")
print("Результат функции деления: " + f" {m.divide()}")
