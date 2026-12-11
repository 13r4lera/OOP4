#!/usr/bin/env python3
# -*- coding: utf-8 -*-

from tasks.task_2.integer.module import Integer


class Binary(Integer):
    @property
    def base(self):
        return 2

    def add(self, other):
        result = self.to_int() + self._other_value(other)
        return Binary(format(result, "b"))

    def subtract(self, other):
        result = self.to_int() - self._other_value(other)
        return Binary(format(result, "b"))

    def multiply(self, other):
        result = self.to_int() * self._other_value(other)
        return Binary(format(result, "b"))

    def divide(self, other):
        result = self.to_int() // self._other_value(other)
        return Binary(format(result, "b"))

    def __str__(self):
        return self._text()
