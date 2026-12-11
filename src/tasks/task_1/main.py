#!/usr/bin/env python3
# -*- coding: utf-8 -*-

# Составить программу с использованием иерархии классов.
# Номер варианта необходимо получить у преподавателя.
# В раздел программы, начинающийся после инструкции
# if __name__ == '__main__': добавить код, демонстрирующий
# возможности разработанных классов.
#
# Вариант 12.
# Реализовать класс-оболочку Number для числового типа float.
# Реализовать методы сложения и деления. Создать производный
# класс Real, в котором реализовать метод возведения
# в произвольную степень и метод для вычисления логарифма числа.

from tasks.task_1.number.module import Number
from tasks.task_1.real.module import Real


def main():
    first = Number(12)
    second = Number(4)

    print("Класс Number")
    print(f"Первое число: {first}")
    print(f"Второе число: {second}")
    print(f"Сложение: {first.add(second)}")
    print(f"Деление: {first.divide(second)}")

    real = Real(16)

    print("\nКласс Real")
    print(f"Исходное число: {real}")
    print(f"Сложение: {real.add(Number(4))}")
    print(f"Деление: {real.divide(Number(4))}")
    print(f"Возведение в степень 2: {real.power(2)}")
    print(f"Возведение в степень 0.5: {real.power(0.5)}")
    print(f"Логарифм по основанию 2: {real.logarithm(2)}")


if __name__ == "__main__":
    main()
