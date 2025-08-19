# На предыдущем шаге мы реализовали функцию-замыкание create_accumulator, которая накапливала сумму,
# начиная с нуля. Давайте ее усовершенствуем, чтобы она могла начинать суммировать, начиная с определенного значения.
# Это значение мы ей будем передавать, но оно является необязательным.  Посмотрите пример ниже:
#
# summator_1 = create_accumulator(100)
# print(summator_1(1)) # печатает 101
# print(summator_1(5)) # печатает 106
# print(summator_1(2)) # печатает 108
#
# summator_2 = create_accumulator()
# print(summator_2(3)) # печатает 3
# print(summator_2(4)) # печатает 7
# Во втором примере мы не передали значение и значит сумма по умолчанию должна считаться с нуля.
# Необходимо только определить функцию-замыкание create_accumulator, остальное мы сделаем за вас
#
# Sample Input 1:
#
# summator_1 = create_accumulator(200)
# print(summator_1(5))
# print(summator_1(7))
# print(summator_1(2))
#
# summator_2 = create_accumulator()
# print(summator_2(3))
# print(summator_2(6))
# Sample Output 1:
#
# 205
# 212
# 214
# 3
# 9
# _______________________________________________________________________________________________________________________
# Sample Input 2:
#
# closure = create_accumulator(300)
#
# print(closure(4))
# print(closure(400))
# print(closure(4.5))
# print(closure(0.5))
#
# closure_2 = create_accumulator()
#
# print(closure_2(0))
# print(closure_2(1))
# print(closure_2(3))
# print(closure_2(7))
# Sample Output 2:
#
# 304
# 704
# 708.5
# 709.0
# 0
# 1
# 4
# 11
# _______________________________________________________________________________________________________________________
from functools import total_ordering


def create_accumulator():
    a = []
    def accumulator(x = 0):
        a.append(x)
        return sum(a)
    return accumulator

def create_accumulator(start = 0):
    total = start
    def accumulator(x):
        nonlocal total
        total = total + x
        return total
    return accumulator

summator_1 = create_accumulator(100)
print(summator_1(1)) # печатает 101
print(summator_1(5)) # печатает 106
print(summator_1(2)) # печатает 108

summator_2 = create_accumulator()
print(summator_2(3)) # печатает 3
print(summator_2(4)) # печатает 7