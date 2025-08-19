# Напишите декоратор add_args, который добавляет к переданным аргументам еще два значения: строку «begin» в начало аргументов,
# строку «end» в конец. Также декоратор должен сохранить первоначальное имя декорируемой функции и ее строку документации
#
# Sample Input 1:
# @add_args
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
# begin, hello, world, my, name is, Artem, end
# begin, my, name is, Artem, end
# concatenate
# Возвращает конкатенацию переданных строк

from functools import wraps
def add_args(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        modified_args = ("begin",) + args + ("end",)
        return func(*modified_args, **kwargs)
    return wrapper

@add_args
def concatenate(*args):
    """
    Возвращает конкатенацию переданных строк
    """
    return ', '.join(args)


print(concatenate('hello', 'world', 'my', 'name is', 'Artem'))
print(concatenate('my', 'name is', 'Artem'))
print(concatenate.__name__)
print(concatenate.__doc__.strip())