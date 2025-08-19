#=========================================================== Резервация столов: изменение требований
# Через некоторое время менеджеры ресторана поняли, что помимо имени клиента, они бы еще хотели хранить его принадлежность к статусу VIP клиента.
# Соответственно, они бы хотели изменить структуру хранения резерваций на следующую:
# tables = {
#     1: {'name': 'Andrey', 'is_vip': True},
#     2: None,
#     3: None,
#     4: None,
#     5: {'name': 'Vasiliy', 'is_vip': False},
#     6: None,
#     7: None,
#     8: None,
#     9: None,
# }
# Здесь мы видим, что информация о клиенте хранится во вложенном словаре, у которого имеются два ключа name и is_vip.
#
# Исходя из новой структуры данных, ваша задача теперь сделать рефакторинг кода функции reserve_table.
# Теперь она должна принимать не два аргумента, а три: номер стола, имя клиента и статус VIP.
# Делать проверку свободен ли стол и если она пройдена, сохранять данные в описанной выше структуре
# Для успешного прохождения тестов скопируйте также реализацию функции delete_reservation  из задания «Резервация столов» и все ее
# зависимости от других функций, если они были
# Sample Input 1:
# tables = {
#     1: {'name': 'Andrey', 'is_vip': True},
#     2: None,
#     3: None,
#     4: None,
#     5: {'name': 'Vasiliy', 'is_vip': False},
#     6: None,
#     7: None,
#     8: None,
#     9: None,
# }
# print(tables)
# reserve_table(3, 'Gena', True)
# reserve_table(4, 'Artem', False)
# reserve_table(5, 'Artur', True)  # Артур не должен занять место Василия
# print(tables)
# Sample Output 1:
# {1: {'name': 'Andrey', 'is_vip': True}, 2: None, 3: None, 4: None, 5: {'name': 'Vasiliy', 'is_vip': False}, 6: None, 7: None, 8: None, 9: None}
# {1: {'name': 'Andrey', 'is_vip': True}, 2: None, 3: {'name': 'Gena', 'is_vip': True}, 4: {'name': 'Artem', 'is_vip': False}, 5: {'name': 'Vasiliy', 'is_vip': False}, 6: None, 7: None, 8: None, 9: None}
#______________________________________________________________________________________________________________________________
# Sample Input 2:
# tables = {
#     1: {'name': 'Andrey', 'is_vip': True},
#     2: None,
#     3: None,
#     4: None,
#     5: {'name': 'Vasiliy', 'is_vip': False},
#     6: None,
#     7: None,
#     8: None,
#     9: None,
# }
# print(tables)
# delete_reservation(5)
# delete_reservation(4)
# reserve_table(9, 'Igor', False)
# reserve_table(8, 'Nika', False)
# reserve_table(7, 'Zhanna', False)
# print(tables)
# Sample Output 2:
# {1: {'name': 'Andrey', 'is_vip': True}, 2: None, 3: None, 4: None, 5: {'name': 'Vasiliy', 'is_vip': False}, 6: None, 7: None, 8: None, 9: None}
# {1: {'name': 'Andrey', 'is_vip': True}, 2: None, 3: None, 4: None, 5: None, 6: None, 7: {'name': 'Zhanna', 'is_vip': False}, 8: {'name': 'Nika', 'is_vip': False}, 9: {'name': 'Igor', 'is_vip': False}}

tables = {
    1: {'name': 'Andrey', 'is_vip': True},
    2: None,
    3: None,
    4: None,
    5: {'name': 'Vasiliy', 'is_vip': False},
    6: None,
    7: None,
    8: None,
    9: None,
}

# Проверка доступности стола
def is_table_free(num_table):
    return tables.get(num_table) is None

# Получение списка свободных столов
def get_free_tables():
    return [table_num for table_num, client in tables.items() if client is None]

# Резервирование стола
def reserve_table(num_table, customer_name, is_vip):
    if is_table_free(num_table):
        tables[num_table] = {'name': customer_name, 'is_vip': is_vip}

# Отмена бронирования
def delete_reservation(num_table):
    tables[num_table] = None

print(tables)
reserve_table(3, 'Gena', True)
reserve_table(4, 'Artem', False)
reserve_table(5, 'Artur', True)  # Артур не должен занять место Василия
print(tables)