# Затем создайте функцию compute, которая принимает список функций и произвольное количество значений.
# Функция compute должна применить каждую функцию к каждому значению в переданном порядке и сформировать из
# полученных значений новый список, который и будет возвращаться в качестве ответа
# Sample Input 1:
# def square(num):
#     return num ** 2
#
# def inc(num):
#     return num + 1
#
# def dec(num):
#     return num - 1
#
# print(compute([square, inc, dec], 10))
# Sample Output 1:
# [100, 11, 9]
# ______________________________________________________________________________________________________________________________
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
# print(compute([inc, dec, square], 10, 20, 30, 40))
# Sample Output 2:
# [11, 21, 31, 41, 9, 19, 29, 39, 100, 400, 900, 1600]
# ______________________________________________________________________________________________________________________________

def square(num):
    return num ** 2

def inc(num):
    return num + 1

def dec(num):
    return num - 1

def compute(funcs, *nums):
    # Применяем каждую функцию к каждому числу и собираем результаты в плоский список
    return [func(num) for func in funcs for num in nums]


print(compute([square, inc, dec], 10))  # Вывод: [100, 11, 9]

print(compute([inc, dec, square], 10, 20, 30, 40))
# Вывод: [11, 9, 100, 21, 19, 400, 31, 29, 900, 41, 39, 1600]
