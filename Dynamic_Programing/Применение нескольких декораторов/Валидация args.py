# Напишите декоратор validate_all_args_str, который проверяет на корректность (валидирует) переданные
# позиционные аргументы. Корректным он считает любое строковое значение, стоящее в позиционном аргументе;
# ключевые аргументы при проверке игнорируются. Если было передано хотя бы одно не строковое значение в позиционный
# аргумент, функция-декоратор validate_all_args_str должна
import functools


# 1. вывести на экран фразу «Все аргументы должны быть строками»;
#
# 2. вернуть None и не запускать оригинальную функцию

# Если же все аргументы корректны, validate_all_args_str запускает оригинальную функцию со всеми переданными значениями.

# Sample Input 1:
# 
# @validate_all_args_str
# def concatenate(*args):
#     result = ""
#     for arg in args:
#         result += arg
#     return result
# 
# 
# print(concatenate("Ну", "Когда", "Уже", "Я", "Выучу", "Питон?"))
# Sample Output 1:
# 
# НуКогдаУжеЯВыучуПитон?
# Sample Input 2:
# 
# @validate_all_args_str
# def concatenate(**kwargs):
#     result = ""
#     for arg in kwargs.values():
#         result += str(arg)
#     return result
# 
# 
# print(concatenate(a="Я", b="Выучу", c="Этот", d="Питон", e="!"))
# Sample Output 2:
# 
# ЯВыучуЭтотПитон!
# Sample Input 3:
# 
# @validate_all_args_str
# def concatenate(*args):
#     result = ""
#     for arg in args:
#         result += arg
#     return result
# 
# 
# print(concatenate("Через", 9, "Месяцев"))
# Sample Output 3:
# 
# Все аргументы должны быть строками
# None

def validate_all_args_str(func):
    def wrapper(*args, **kwargs):
        # Проверяем, что все позиционные аргументы — строки
        if any(not isinstance(arg, str) for arg in args):
            print("Все аргументы должны быть строками")
            return None
        # Если все аргументы корректны, вызываем оригинальную функцию
        return func(*args, **kwargs)
    return wrapper

@validate_all_args_str
def concatenate(*args):
    result = ""
    for arg in args:
        result += arg
    return result

# Пример использования
print(concatenate("Ну", "Когда", "Уже", "Я", "Выучу", "Питон?"))  # НуКогдаУжеЯВыучуПитон?
# print(concatenate("Один", "Два", 3))  # Все аргументы должны быть строками