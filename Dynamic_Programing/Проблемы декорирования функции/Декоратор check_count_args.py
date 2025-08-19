# Напишите декоратор check_count_args, который проверяет количество переданных аргументов.
# Проверка заключается в следующем:
#
# в оригинальную функцию должно быть передано только два аргумента и неважно позиционно или по ключу.
# Если это условие выполняется, возвращаем результат вызова оригинальной функции
#
# Если передано меньшее количество, декоратор должен вывести строку «Not enough arguments»
# и не должен запускать оригинальную функцию;
#
# Если передано более двух аргументов, то декоратор должен вывести строку «Too many arguments»
# и не должен запускать оригинальную функцию.
#
# Не забывайте сохранять имя функции и строку документации.
# Для решения необходимо написать только реализацию декоратора check_count_args

# Sample Input 1:
#
# @check_count_args
# def add_numbers(x, y):
#     """Return sum of x and y"""
#     return x + y
#
#
# print(add_numbers(4, 5))
# print(add_numbers.__name__)
# print(add_numbers.__doc__.strip())
# Sample Output 1:
#
# 9
# add_numbers
# Return sum of x and y

from functools import wraps
import inspect

def check_count_args(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        return func(*args, **kwargs)
    return wrapper

sig

@check_count_args
def add_numbers(x, y):
    """Return sum of x and y"""
    return x + y


print(add_numbers(4, 5))
print(add_numbers.__name__)
print(add_numbers.__doc__.strip())
