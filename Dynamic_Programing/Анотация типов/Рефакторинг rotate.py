# Рефакторинг rotate
# Перепишите функцию rotate так, чтобы она стала работать не со списками, а с кортежами.
# Для этого выполните следующие шаги:
#
#     1️⃣ переименовать параметр lst - в tpl. Теперь функция будет принимать не список,
#     а кортеж целых или вещественных чисел
#
#     2️⃣ изменится тип возвращаемого значения. Вместо списка функция rotate теперь должна возвращать кортеж.
#     Остальная логика программы не меняется
#
#     3️⃣ док строку изменить на «Функция выполняет циклический сдвиг кортежа на shift позиций вправо (shift>0)
#     или влево (shift<0)»
#
# Sample Input 1:
#
# print(rotate.__doc__)
# print(rotate.__annotations__)
# print(rotate((1, 2, 3, 4, 5, 6, 7), 2))
# Sample Output 1:
#
# Функция выполняет циклический сдвиг кортежа на shift позиций вправо (shift>0) или влево (shift<0)
# {'tpl': tuple[int | float, ...], 'shift': <class 'int'>, 'return': tuple[int | float, ...]}
# (6, 7, 1, 2, 3, 4, 5)
# Sample Input 2:
#
# print(rotate.__doc__)
# print(rotate.__annotations__)
# print(rotate((1, 2, 3, 4, 5, 6, 7), -3))
# Sample Output 2:
#
# Функция выполняет циклический сдвиг кортежа на shift позиций вправо (shift>0) или влево (shift<0)
# {'tpl': tuple[int | float, ...], 'shift': <class 'int'>, 'return': tuple[int | float, ...]}
# (4, 5, 6, 7, 1, 2, 3)
# Sample Input 3:
#
# print(rotate((1, 2, 3, 4, 5, 6, 7), -10))
# Sample Output 3:
#
# (4, 5, 6, 7, 1, 2, 3)
def rotate(tpl: tuple[int | float, ...], shift: int = 1) -> tuple[int | float, ...]:
    """
    Функция выполняет циклический сдвиг кортежа на shift позиций вправо (shift>0) или влево (shift<0)
    """
    normalized_shift = shift % len(tpl)

    if normalized_shift > 0:
        rotated_tuple = tpl[-normalized_shift:] + tpl[:-normalized_shift]
    elif normalized_shift < 0:
        rotated_tuple = tpl[-normalized_shift:] + tpl[:-normalized_shift]
    else:
        rotated_tuple = tpl[:]

    return rotated_tuple

print(rotate.__doc__)
print(rotate.__annotations__)
print(rotate((1, 2, 3, 4, 5, 6, 7), 2))