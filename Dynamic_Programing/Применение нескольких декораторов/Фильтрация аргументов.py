# Ваша задача создать два декоратора
#
#     1️⃣ filter_even, который фильтрует только позиционные аргументы.
#     Среди всех переданных значений он оставляет только четные числа, False и коллекции, длина которых четная
#
#     2️⃣ delete_short, который фильтрует только именованные аргументы. Среди всех переданных значений он оставляет только те,
#     имена которых более четырех символов
# Sample Input 1:
#
# @delete_short
# def info_kwargs(**kwargs):
#     """Выводит информацию о переданных kwargs"""
#     for k, v in sorted(kwargs.items()):
#         print(f'{k} = {v}')
#
# info_kwargs(first_name="John", last_name="Doe", age=33)
# Sample Output 1:
#
# first_name = John
# last_name = Doe
# Sample Input 2:
#
# @filter_even
# def concatenate(*args):
#     result = ""
#     for arg in args:
#         result += arg
#     return result
#
# print(concatenate("Ну", "Когда", "Уже", "Я", "Выучу", "Питон?"))
# Sample Output 2:
#
# НуПитон?
def filter_even(func):
    def wrapper(*args, **kwargs):
        # Фильтруем только позиционные аргументы
        filtered_args = [arg for arg in args if (
            isinstance(arg, int) and arg % 2 == 0 or  # Четные числа
            arg is False or                            # Значение False
            hasattr(arg, '__len__') and len(arg) % 2 == 0  # Коллекции с чётной длиной
        )]
        return func(*filtered_args, **kwargs)
    return wrapper


def delete_short(func):
    def wrapper(*args, **kwargs):
        # Фильтруем только именованные аргументы
        filtered_kwargs = {k: v for k, v in kwargs.items() if len(k) > 4}
        return func(*args, **filtered_kwargs)
    return wrapper

@filter_even
def concatenate(*args):
    result = ""
    for arg in args:
        result += arg
    return result

print(concatenate("Ну", "Когда", "Уже", "Я", "Выучу", "Питон?"))