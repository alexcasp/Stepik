# Давайте теперь создадим функцию print_goods, которая печатает список покупок. На вход она будет принимать произвольное количество значений,
# а товаром мы будем считать любые непустые строки. Следовательно, все числа, списки, словари и другие нестроковые объекты вам нужно будет проигнорировать.
# Функция print_goods должна печатать список товаров в виде: «<Порядковый номер товара>. <Название товара>». На примерах ниже вы можете посмотреть
# как должна работать функция print_goods
# print_goods('apple', 'banana', 'orange')
# # Программа должна вывести следующее:
# 1. apple
# 2. banana
# 3. orange
# print_goods(1, True, 'Грушечка', '', 'Pineapple')
# # Программа должна вывести следующее:
# 1. Грушечка
# 2. Pineapple
# В случае, если среди переданных значений не встретится ни одного товара, необходимо распечатать фразу «Нет товаров»
# print_goods([], {}, 1, 2)
# # Программа должна вывести следующее:
# Нет товаров
# Вам необходимо написать только определение функции print_goods
# Sample Input 1:
# print_goods('apple', 'banana', 'orange')
# Sample Output 1:
# 1. apple
# 2. banana
# 3. orange
# Sample Input 2:
# print_goods(1, True, 'Грушечка', '', 'Pineapple')
# Sample Output 2:
# 1. Грушечка
# 2. Pineapple
def print_goods(*args):
    a = []
    for i in args:
        if isinstance(i, str) and i.isalpha():
            a.append(i)
    for k, v in enumerate(a):
        print(f'{k + 1}. {v}')
    if isinstance(i, str) == False:
        print('Нет товаров')


print_goods([], {}, 1, 2)
# print_goods('apple', 'banana', 'orange')
print_goods(1, True, 'Грушечка', '', 'Pineapple')