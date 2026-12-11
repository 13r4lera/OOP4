#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import pytest

from tasks.task_2.binary.module import Binary
from tasks.task_2.decimal.module import Decimal
from tasks.task_2.integer.module import Integer
from tasks.task_2.main import display
from tasks.task_2.reader.module import Reader


def test_abstract_class():
    with pytest.raises(TypeError):
        Integer("12")


@pytest.mark.parametrize(
    "number_type, first, second, expected",
    [
        (Decimal, "12", "3", ("15", "9", "36", "4")),
        (Binary, "1100", "11", ("1111", "1001", "100100", "100")),
    ],
)
def test_arithmetic(number_type, first, second, expected):
    first = number_type(first)
    second = number_type(second)

    assert str(first.add(second)) == expected[0]
    assert str(first.subtract(second)) == expected[1]
    assert str(first.multiply(second)) == expected[2]
    assert str(first.divide(second)) == expected[3]


@pytest.mark.parametrize(
    "number_type, value, digits, base",
    [
        (Decimal, "123", [1, 2, 3], 10),
        (Binary, "101", [1, 0, 1], 2),
    ],
)
def test_digits(number_type, value, digits, base):
    number = number_type(value)

    assert isinstance(number, Integer)
    assert number.digits == digits
    assert number.base == base


def test_negative_numbers():
    assert str(Decimal("3").subtract(Decimal("5"))) == "-2"
    assert str(Binary("1").subtract(Binary("11"))) == "-10"


@pytest.mark.parametrize(
    "number_type, value",
    [
        (Decimal, "12a"),
        (Binary, "102"),
    ],
)
def test_invalid_numbers(number_type, value):
    with pytest.raises(ValueError):
        number_type(value)


@pytest.mark.parametrize("number_type", [Decimal, Binary])
def test_division_by_zero(number_type):
    with pytest.raises(ZeroDivisionError):
        number_type("1").divide(number_type("0"))


def test_different_types():
    with pytest.raises(TypeError):
        Decimal("12").add(Binary("11"))


def test_reader(monkeypatch):
    monkeypatch.setattr("builtins.input", lambda _: "123")

    number = Reader.read(Decimal, "Введите число: ")

    assert str(number) == "123"


def test_display(capsys):
    display(Decimal("12"))
    display(Binary("1100"))

    assert capsys.readouterr().out == "12\n1100\n"
