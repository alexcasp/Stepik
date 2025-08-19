# Напишите декоратор repeater, который трижды вызывает декорированную функцию
#
# Ваша задача написать только определение функции декоратора repeater


# Sample Input 1:
#
# @repeater
# def multiply(num1, num2):
#     print(num1 * num2)
#
# multiply(9, 4)
# Sample Output 1:
# 36
# 36
# 36

def repeater(func):
    def wrapper(*args, **kwargs):
        for _ in range(3):
            func(*args, **kwargs)
    return wrapper


@repeater
def multiply(num1, num2):
    print(num1 * num2)