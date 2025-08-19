#                                        Проверка на високосность
# Напишите функцию is_leap, которая проверяет является ли переданный год високосным или нет.
#
# Високосным является год, номер которого делится на 4, но не делится на 100, или же номер которого делится на 400.
#
# Напишите только определение функции is_leap

# Sample Input 1:
#
# print(is_leap(1900))
# Sample Output 1:
#
# False

# Sample Input 2:
#
# print(is_leap(2000))
# Sample Output 2:
#
# True

def is_leap(year):
    if year % 4 == 0 and year % 100 != 0 or year % 400 == 0:
        return True
    else:
        return False


print(is_leap(1900))
