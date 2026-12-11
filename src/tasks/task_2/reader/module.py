#!/usr/bin/env python3
# -*- coding: utf-8 -*-


class Reader:
    @staticmethod
    def read(number_type, prompt):
        return number_type(input(prompt))
