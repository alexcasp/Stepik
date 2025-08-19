# Чистый lstrip
# Напишите функцию lstrip, которая принимает список lst и значение value.
# Функция lstrip должна теперь создать новый список, который является копией lst,
# но без элементов в самом начале, равных значению value. Изначальный список, переданный в lst, не должен измениться
# Sample Input 1:
# data = [0, 0, 1, 0, 2, 3]
# print(data)
# print(lstrip(data, 0))
# print(data)
# Sample Output 1:
# [0, 0, 1, 0, 2, 3]
# [1, 0, 2, 3]
# [0, 0, 1, 0, 2, 3]


def lstrip(lst, value):
    # Создаём копию исходного списка
    new_lst = lst.copy()

    # Пока первый элемент списка равен value, удаляем его
    while new_lst and new_lst[0] == value:
        del new_lst[0]

    # Возвращаем новый список
    return new_lst


# Основной код
data = [0, 0, 1, 0, 2, 3]
print(data)  # Исходный список
print(lstrip(data, 0))  # Новообразованный список
print(data)