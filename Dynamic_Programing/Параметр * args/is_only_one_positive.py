# Напишите функцию is_only_one_positive, которая принимает произвольное количество числовых аргументов и возвращает True,
# когда из всех переданных значений только одно положительное, в противном случае верните False
# Вам необходимо написать только определение функции is_only_one_positive
# Sample Input 1:
# print(is_only_one_positive())
# Sample Output 1:
# False
# ____________________________________________________________________________________
# Sample Input 2:
# print(is_only_one_positive(1))
# Sample Output 2:
# True
# ____________________________________________________________________________________
# Sample Input 3:
# print(is_only_one_positive(-1, 2))
# Sample Output 3:
# True
# ____________________________________________________________________________________
from numpy.ma.core import count


def is_only_one_positive(*args):
    count = 0
    for i in args:
        if i >= 1:
            count += 1
    if count == 1:
        return True
    else:
        return False

print(is_only_one_positive(0))