# Перепишите функцию powers из предыдущего урока так, чтобы она вместо кортежа возвращала список
# ============Sample Input:
#
# values = powers(4)
# print(values)
# print(type(values))

# ============Sample Output:
#
# [4, 16, 64]
# <class 'list'>

def powers(num):
    square = num**2
    cube = num**3
    return [num, square, cube]

values = powers(4)
print(values)
print(type(values))