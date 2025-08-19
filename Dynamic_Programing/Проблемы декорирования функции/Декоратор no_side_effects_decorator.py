# Напишите декоратор no_side_effects_decorator, который защищает от побочных эффектов при работе функции —
# то есть не допускает изменения переданных аргументов.
# Особенно важно защититься от таких побочных эффектов, как изменение изменяемых объектов, например списков или словарей.
# 📌 Ваша задача — сделать так, чтобы функция, обёрнутая в декоратор no_side_effects_decorator, не могла изменить
# переданные в неё объекты. При этом функция должна работать корректно и возвращать нужный результат.
# Sample Input 1:
# @no_side_effects_decorator
# def add_element(data, element):
#     data.append(element)
#     return data
#
#
# my_list = [1, 2, 3]
# print('Результат вызова =', add_element(my_list, 4))
# print('Результат вызова =', add_element(my_list, 5))
# print(my_list)
# print(add_element.__name__)
# Sample Output 1:
# Результат вызова = [1, 2, 3, 4]
# Результат вызова = [1, 2, 3, 5]
# [1, 2, 3]
# add_element

import copy
from functools import wraps

def no_side_effects_decorator(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        s_args = [copy.deepcopy(arg) for arg in args]
        s_kwargs = {key: copy.deepcopy(arg) for key, arg in kwargs.items()}

        return func(*args, **kwargs)
    return wrapper

@no_side_effects_decorator
def add_element(data, element):
    data.append(element)
    return data


my_list = [1, 2, 3]
print('Результат вызова =', add_element(my_list, 4))
print('Результат вызова =', add_element(my_list, 5))
print(my_list)
print(add_element.__name__)