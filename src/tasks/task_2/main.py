#!/usr/bin/env python3
# -*- coding: utf-8 -*-

# В следующих заданиях требуется реализовать абстрактный
# базовый класс, определив в нем абстрактные методы и свойства.
# Эти методы определяются в производных классах.
# Для ввода использовать вспомогательный класс Reader,
# позволяющий читать данные с клавиатуры.
# Для вывода использовать методы __str__ или __repr__.
#
# Вызывающая программа должна продемонстрировать все варианты
# вызова переопределенных абстрактных методов.
# Написать функцию вывода, получающую параметры базового
# класса по ссылке и демонстрирующую виртуальный вызов.
#
# Вариант 12.
# Создать абстрактный базовый класс Integer (целое)
# с виртуальными арифметическими операциями и функцией
# вывода на экран. Определить производные классы Decimal
# (десятичное) и Binary (двоичное), реализующие собственные
# арифметические операции и функцию вывода на экран.
# Число представляется массивом, каждый элемент которого -
# цифра.

from tasks.task_2.binary.module import Binary
from tasks.task_2.decimal.module import Decimal
from tasks.task_2.integer.module import Integer
from tasks.task_2.reader.module import Reader


def display(number: Integer):
    print(number)


def main():
    try:
        print("Десятичные числа")

        decimal1 = Reader.read(Decimal, "Введите первое число: ")
        decimal2 = Reader.read(Decimal, "Введите второе число: ")

        print(f"Цифры первого числа: {decimal1.digits}")
        print(f"Система счисления: {decimal1.base}")
        print(f"Сложение: {decimal1.add(decimal2)}")
        print(f"Вычитание: {decimal1.subtract(decimal2)}")
        print(f"Умножение: {decimal1.multiply(decimal2)}")
        print(f"Деление: {decimal1.divide(decimal2)}")

        print("\nДвоичные числа")

        binary1 = Reader.read(Binary, "Введите первое число: ")
        binary2 = Reader.read(Binary, "Введите второе число: ")

        print(f"Цифры первого числа: {binary1.digits}")
        print(f"Система счисления: {binary1.base}")
        print(f"Сложение: {binary1.add(binary2)}")
        print(f"Вычитание: {binary1.subtract(binary2)}")
        print(f"Умножение: {binary1.multiply(binary2)}")
        print(f"Деление: {binary1.divide(binary2)}")

        print("\nДемонстрация полиморфизма:")
        display(decimal1)
        display(binary1)

    except (ValueError, TypeError, ZeroDivisionError) as error:
        print(f"Ошибка: {error}")


if __name__ == "__main__":
    main()
