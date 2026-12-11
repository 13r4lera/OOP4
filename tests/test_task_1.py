#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import pytest

from tasks.task_1.number.module import Number
from tasks.task_1.real.module import Real


def test_number_init():
    number = Number(12)
    assert number.value == 12.0
    assert isinstance(number.value, float)


def test_add():
    assert Number(12).add(Number(4)).value == 16


def test_divide():
    assert Number(12).divide(Number(4)).value == 3


def test_division_by_zero():
    with pytest.raises(ZeroDivisionError):
        Number(12).divide(Number(0))


def test_invalid_number():
    with pytest.raises(TypeError):
        Number("abc")


def test_inheritance():
    real = Real(16)

    assert isinstance(real, Number)
    assert isinstance(real.add(Number(4)), Real)
    assert real.divide(Number(4)).value == 4


def test_power():
    assert Real(16).power(2).value == 256
    assert Real(16).power(0.5).value == 4


def test_logarithm():
    assert Real(16).logarithm(2).value == 4

    with pytest.raises(ValueError):
        Real(-1).logarithm(2)
