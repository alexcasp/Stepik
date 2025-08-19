#========================================================== Выводим список покупок
# Напишите функцию show_list, которая выводит список товаров из корзины (глобальная переменная shopping_list).
# У функции show_list есть необязательный логический параметр include_quantities, по умолчанию принимает значение True.
# Если include_quantities имеет значение True, вы должны выводить имя товара и его количество в следующем формате:
# {количество}x{имя_товара}, иначе необходимо вывести только имя.
# Напишите только реализацию функции show_list
# Sample Input 1:
# shopping_list = {'Bread': 13, 'Potato': 5, 'Milk': 2, 'Orange': 5}
# show_list()
# Sample Output 1:
# 13xBread
# 5xPotato
# 2xMilk
# 5xOrange
# _____________________________________________________________________________________________________________________________
# Sample Input 2:
# shopping_list = {'Bread': 13, 'Potato': 5, 'Milk': 2, 'Orange': 5}
# show_list(include_quantities=False)
# Sample Output 2:
# Bread
# Potato
# Milk
# Orange

shopping_list = {'Bread': 13, 'Potato': 5, 'Milk': 2, 'Orange': 5}

def show_list(include_quantities = True):
    if include_quantities:
        for k, v in shopping_list.items():
            print(f'{v}x{k}')
    else:
        for k, v in shopping_list.items():
            print(f'{k}')

# print(show_list)
show_list(include_quantities = False)