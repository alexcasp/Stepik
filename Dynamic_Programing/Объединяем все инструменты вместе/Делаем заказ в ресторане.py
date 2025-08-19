# Определяем допустимые категории меню
MENU_CATEGORIES = {'salad', 'soup', 'main_dish', 'drink', 'desert'}

def reserve_table(table_number, name, is_vip=False):
    """
    Функция бронирования стола
    """
    global tables
    # Проверяем, что стол существует и не занят
    if table_number in tables and tables[table_number] is None:
        # Создаем запись с именем, статусом VIP и пустым заказом
        tables[table_number] = {
            'name': name,
            'is_vip': is_vip,
            'order': {}
        }
        return True
    return False

def make_order(table_number, **kwargs):
    """
    Функция добавления заказа для стола
    """
    global tables
    # Проверяем, что стол существует и занят
    if table_number in tables and tables[table_number] is not None:
        # Обновляем заказ, добавляя элементы из допустимых категорий в списки
        for key, value in kwargs.items():
            if key in MENU_CATEGORIES:
                # Разбиваем строку на список, если передана строка с запятыми
                items = value.split(',') if isinstance(value, str) else [value]
                # Если категория уже существует, добавляем к списку
                if key in tables[table_number]['order']:
                    tables[table_number]['order'][key].extend(items)
                else:
                    # Иначе создаем новый список для категории
                    tables[table_number]['order'][key] = items

def delete_order(*, number_table, delete_all=False, **kwargs):
    """
    Функция удаления заказа для стола
    """
    global tables
    # Проверяем, что стол существует и занят
    if number_table in tables and tables[number_table] is not None:
        if delete_all:
            # Полностью очищаем заказ
            tables[number_table]['order'] = {}
        else:
            # Удаляем только указанные категории, если их значение True
            for key, value in kwargs.items():
                if key in MENU_CATEGORIES and value is True:
                    tables[number_table]['order'].pop(key, None)