#!/usr/bin/env python3
# -*- coding: utf-8 -*-

from tasks.task_2.integer.module import Integer


class Decimal(Integer):
    @property
    def base(self):
        return 10

    def add(self, other):
        result = self.to_int() + self._other_value(other)
        return Decimal(str(result))

    def subtract(self, other):
        result = self.to_int() - self._other_value(other)
        return Decimal(str(result))

    def multiply(self, other):
        result = self.to_int() * self._other_value(other)
        return Decimal(str(result))

    def divide(self, other):
        result = self.to_int() // self._other_value(other)
        return Decimal(str(result))

    def __str__(self):
        return self._text()
