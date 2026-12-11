#!/usr/bin/env python3
# -*- coding: utf-8 -*-


class Number:
    def __init__(self, value):
        if type(value) not in (int, float):
            raise TypeError("Значение должно быть числом")

        self.value = float(value)

    def add(self, other):
        return type(self)(self.value + other.value)

    def divide(self, other):
        if other.value == 0:
            raise ZeroDivisionError("Деление на ноль")

        return type(self)(self.value / other.value)

    def __str__(self):
        return str(self.value)
