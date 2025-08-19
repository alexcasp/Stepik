# Monkey patch -  это прием в программировании, который используется для динамического изменения
# поведения фрагмента кода во время выполнения.
# Ваша задача написать декоратор monkey_patching, который заменяет значения всех переданных аргументов при вызове
# оригинальной функции следующим образом:
#     ➕   значение каждого позиционного аргумента заменяется на строку «Monkey»
#     ➕   значение каждого именованного аргумента заменяется на строку «patching»



# Sample Input 1:
#
# @monkey_patching
# def concatenate(*args):
#     """
#     Возвращает конкатенацию переданных строк
#     """
#     return ', '.join(args)
#
#
# print(concatenate('hello', 'world', 'my', 'name is', 'Artem'))
# print(concatenate('my', 'name is', 'Artem'))
# print(concatenate.__name__)
# print(concatenate.__doc__.strip())
# Sample Output 1:
#
# Monkey, Monkey, Monkey, Monkey, Monkey
# Monkey, Monkey, Monkey
# concatenate
# Возвращает конкатенацию переданных строк

from functools import wraps

def monkey_patching(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        # Заменяем позиционные аргументы на "Monkey"
        patched_args = ["Monkey"] * len(args)
        # Заменяем именованные аргументы на "patching"
        patched_kwargs = {k: "patching" for k in kwargs}
        return func(*patched_args, **patched_kwargs)
    return wrapper

@monkey_patching
def info_kwargs(**kwargs):
    """Выводит информацию о переданных kwargs"""
    for k, v in sorted(kwargs.items()):
        print(f'{k} = {v}')

info_kwargs(first_name="John", last_name="Doe", age=33)
info_kwargs(c=43, b= 32, a=32)
print(info_kwargs.__name__)
print(info_kwargs.__doc__.strip())


