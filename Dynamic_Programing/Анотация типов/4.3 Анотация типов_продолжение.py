# Напишите функцию rotate , которая имеет следующие параметры
#     ✔️  lst - список чисел (целых или вещественных)
#     ✔️  shift - целое число, обозначающее сдвиг. По умолчанию равен 1
# Функция rotate должна выполнить циклический сдвиг элементов списка на shift позиций и вернуть в качестве ответа
# новый список со смещенными значениями. Если значение shift положительно, сдвиг необходимо производить вправо,
# если отрицательно — влево.
# На картинке ниже показан результат циклического сдвига элементов списка на единицу влево (источник картинки)
# Дополнительные условия для задания:
#     1️⃣ Функция rotate  должна быть чистой
#     2️⃣ необходимо проаннотировать параметры функции rotate  и ее возврат без использования модуля typing.
#        Для тестов важен порядок следования типов
#     3️⃣ добавьте док-строку с содержанием «Функция выполняет циклический сдвиг списка на shift позиций вправо(shift>0)
#     или влево(shift<0)»
# Sample Input 1:
# nums = [1, 2, 3, 4]
# new_nums = rotate(nums)
# print(nums)
# print(new_nums)
# Sample Output 1:
# [1, 2, 3, 4]
# [4, 1, 2, 3]
# Sample Input 2:
# print(rotate.__doc__)
# print(rotate.__annotations__)
# print(rotate([1, 2, 3, 4, 5, 6], 2))
# Sample Output 2:
# Функция выполняет циклический сдвиг списка на shift позиций вправо(shift>0) или влево(shift<0)
# {'lst': list[int | float], 'shift': <class 'int'>, 'return': list[int | float]}
# [5, 6, 1, 2, 3, 4]
# Sample Input 3:
# print(rotate.__doc__)
# print(rotate.__annotations__)
# print(rotate([1, 2, 3, 4, 5, 6], -3))
# Sample Output 3:
# Функция выполняет циклический сдвиг списка на shift позиций вправо(shift>0) или влево(shift<0)
# {'lst': list[int | float], 'shift': <class 'int'>, 'return': list[int | float]}
# [4, 5, 6, 1, 2, 3]
from pygments.lexer import words


# def rotate(lst: list(int | float), shift: int = 1) -> list[int | float]:
# 	pass

def rotate(lst: list[int | float], shift: int = 1) -> list[int | float]:
	"""
    Функция выполняет циклический сдвиг списка на shift позиций вправо(shift>0) или влево(shift<0)
    """
	normalized_shift = shift % len(lst)
	if normalized_shift > 0:
		rotated_list = lst[-normalized_shift:] + lst[:-normalized_shift]
	elif normalized_shift < 0:
		rotated_list = lst[-normalized_shift:] + lst[:-normalized_shift]
	else:
		rotated_list = lst[:]

	return rotated_list


nums = [1, 2, 3, 4]
new_nums = rotate(nums)
print(nums)
print(new_nums)
print(1 % len(nums))