#!/usr/bin/env python3
# -*- coding: utf-8 -*-

from abc import ABC, abstractmethod


class Integer(ABC):
    def __init__(self, value):
        if not isinstance(value, str):
            raise TypeError("Число должно быть задано строкой")

        value = value.strip()
        self._negative = value.startswith("-")

        if value.startswith(("-", "+")):
            value = value[1:]

        allowed = "0123456789"[: self.base]

        if not value or any(digit not in allowed for digit in value):
            raise ValueError("Некорректное число")

        value = value.lstrip("0") or "0"
        self._digits = [int(digit) for digit in value]

        if value == "0":
            self._negative = False

    @property
    @abstractmethod
    def base(self):
        pass

    @property
    def digits(self):
        return self._digits.copy()

    def to_int(self):
        result = 0

        for digit in self._digits:
            result = result * self.base + digit

        return -result if self._negative else result

    def _other_value(self, other):
        if type(self) is not type(other):
            raise TypeError("Числа должны принадлежать одному классу")

        return other.to_int()

    def _text(self):
        sign = "-" if self._negative else ""
        return sign + "".join(map(str, self._digits))

    @abstractmethod
    def add(self, other):
        pass

    @abstractmethod
    def subtract(self, other):
        pass

    @abstractmethod
    def multiply(self, other):
        pass

    @abstractmethod
    def divide(self, other):
        pass

    @abstractmethod
    def __str__(self):
        pass
