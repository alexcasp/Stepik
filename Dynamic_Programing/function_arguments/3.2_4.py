#===================================================== Пересечение списка
# Определите функцию overlapping, которая принимает два списка и возвращает True, если у них есть хотя бы один общий элемент,
# в противном случае — False.
# ВЫ можете решать задачу удобным для вас способом, но попробуйте реализовать
# с использованием функции is_member из предыдущего шага.
#
# Sample Input 1:
# print(overlapping(['nope', 'nothing', 'in'], ['common']))
# Sample Output 1:
# False
#____________________________________________________________________________________
# Sample Input 2:
# print(overlapping(['this', 'might', 'work'], ['or', 'maybe', 'this']))
# Sample Output 2:
# True
#____________________________________________________________________________________

def overlapping(x, y):
    for word in x:
        for word1 in y:
            if word == word1:
                return True
    return False

print(overlapping(['nope', 'nothing', 'in'], ['common']))