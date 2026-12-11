#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import math

from tasks.task_1.number.module import Number


class Real(Number):
    def power(self, exponent):
        return Real(math.pow(self.value, exponent))

    def logarithm(self, base=math.e):
        return Real(math.log(self.value, base))
