# Напишите декоратор validate_all_kwargs_int_pos, который проверяет на корректность переданные именованные аргументы.
# Корректным будет считаться именованный аргумент, значение которого является целым положительным числом.
# Позиционные аргументы игнорируются во время проверки декоратора validate_all_kwargs_int_pos.
#
# Если было передано хотя бы одно некорректное значение в именованный аргумент,
# функция-декоратор validate_all_kwargs_int_pos должна:
#
# 1. вывести на экран фразу «Все именованные аргументы должны быть положительными числами»;
# 2. вернуть None и не запускать оригинальную  функцию.
# Если же все аргументы корректны, validate_all_kwargs_int_pos запускает оригинальную функцию со всеми переданными значениями.
#
# Также для проверки вам необходимо скопировать из предыдущего шага реализацию декоратора validate_all_args_str,
# потому что в проверках будет использоваться валидация сразу и на *args, и на **kwargs
# Sample Input 1:
#
# @validate_all_kwargs_int_pos
# def concatenate(*args, **kwargs):
#     result = ""
#     for arg in args + tuple(kwargs.values()):
#         result += str(arg)
#     return result
#
#
# print(concatenate(a="i", b='Love', c="Python"))
# Sample Output 1:
#
# Все именованные аргументы должны быть положительными числами
# None
# Sample Input 2:
#
# @validate_all_kwargs_int_pos
# def concatenate(*args, **kwargs):
#     result = ""
#     for arg in args + tuple(kwargs.values()):
#         result += str(arg)
#     return result
#
#
# print(concatenate(a=10, b=20, c=50))
# Sample Output 2:
#
# 102050
# from curses import wrapper

def validate_all_kwargs_int_pos(func):
    def wrapper(*args, **kwargs):
        if any(not isinstance(val, int) or val <= 0 for val in kwargs.values()):
            print("Все аргументы должны быть строками")
            return None
        return func(*args, **kwargs)
    return wrapper


def validate_all_args_str(func):
    def wrapper(*args, **kwargs):
        # Проверяем, что все позиционные аргументы — строки
        if any(not isinstance(arg, str) for arg in args):
            print("Все аргументы должны быть строками")
            return None
        # Если все аргументы корректны, вызываем оригинальную функцию
        return func(*args, **kwargs)
    return wrapper


@validate_all_kwargs_int_pos
def concatenate(*args, **kwargs):
    result = ""
    for arg in args + tuple(kwargs.values()):
        result += str(arg)
    return result


print(concatenate(a="i", b='Love', c="Python"))