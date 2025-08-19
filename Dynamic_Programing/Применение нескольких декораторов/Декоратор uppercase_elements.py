# Ваша задача написать логику работы декоратора uppercase_elements, который умеет работать с функциями,
# возвращающими коллекции элементов. Задача декоратора uppercase_elements преобразовать каждый строковый
# элемент коллекции к заглавному регистру. В случае, если оригинальная функция возвращает словарь,
# то элементом считаем только строковые ключи словаря.
# Элементы, не являющиеся строкой, не должны изменяться декоратором uppercase_elements
# Гарантируется, что коллекции, возвращаемые оригинальной функцией, не являются вложенными
# Sample Input 1:
#
# @uppercase_elements
# def my_func():
#     return ['monarch', 'Touch', 'officiaL', 'DangerouS', 'breathe']
#
# print(my_func())
# Sample Output 1:
#
# ['MONARCH', 'TOUCH', 'OFFICIAL', 'DANGEROUS', 'BREATHE']


def uppercase_elements(func):
    def wrapper(*args, **kwargs):
        original = func(*args, **kwargs)
        return [el.upper() for el in original]
    return wrapper

@uppercase_elements
def my_func():
    return ['monarch', 'Touch', 'officiaL', 'DangerouS', 'breathe']

print(my_func())
