# Реализуйте декоратор explicit_args, который не позволяет запускать оригинальную функцию,
# если были переданы позиционные аргументы. Декоратор explicit_args должен выводить фразу
# Вы не можете передать позиционные аргументы. Используйте именованный способ передачи значений
# и предотвращать запуск оригинальной функции
# Sample Input 1:
# @explicit_args
# def add(a: int, b: int) -> int:
#     '''Возвращает сумму двух чисел'''
#     return a + b
#
# print(add(10, 20))
# Sample Output 1:
# Вы не можете передать позиционные аргументы. Используйте именованный способ передачи значений
# None
# Sample Input 2:
#
# @explicit_args
# def add(a: int, b: int) -> int:
#     '''Возвращает сумму двух чисел'''
#     return a + b
#
# print(add(a=10, b=20))
# Sample Output 2:
# 30

from functools import wraps

def explicit_args(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        if args:
            print("Вы не можете передать позиционные аргументы. Используйте именованный способ передачи значений")
            return None
        else:
            return func(*args, **kwargs)
    return wrapper


@explicit_args
def add(a: int, b: int) -> int:
    '''Возвращает сумму двух чисел'''
    return a + b

print(add(a = 10, b = 20))
