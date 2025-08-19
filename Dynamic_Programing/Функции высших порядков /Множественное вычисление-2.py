# Затем создайте функцию compute, которая принимает список функций и произвольное количество значений.
# Функция compute должна применить последовательно в переданном порядке все функции сразу к каждому значению
# и сформировать из полученных значений новый список, который и будет возвращаться в качестве ответа
# Sample Input 1:
#
# def square(num):
#     return num ** 2
#
# def inc(num):
#     return num + 1
#
# def dec(num):
#     return num - 1
#
# print(compute([square, inc], 10))
# ____________________________________________________________________________________________________________
# Sample Output 1:
#
# [101]
# Sample Input 2:
#
# def square(num):
#     return num ** 2
#
# def inc(num):
#     return num + 1
#
# def dec(num):
#     return num - 1
#
# print(compute([inc, square, dec], 10, 20, 30, 40))
# Sample Output 2: [120, 440, 960, 1680]
# ____________________________________________________________________________________________________________
from functools import reduce


def square(num):
    return num ** 2

def inc(num):
    return num + 1

def dec(num):
    return num - 1

def compute(funcs, *nums):
    # Применяем каждую функцию к каждому числу последовательно
    return [reduce(lambda acc, func: func(acc), funcs, num) for num in nums]

print(compute([square, inc], 10))