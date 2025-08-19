# Теперь убедитесь, что декоратор Кузьмы из предыдущего задания успешно работает и с другими функциями,
# вне зависимости от количества аргументов и их типов.
#
# Для решения задачи вам необходимо написать только определение функции-декоратора decorator.


def decorator(func):
    def wrapper(*args, **kwargs):
        print('---Start calculation---')
        result = func(*args, **kwargs)
        print(f'---Finish calculation. Result is {result}---')
        # return func
    return wrapper


@decorator
def add_with_factor(*values, factor=1):
    return sum(values) * factor


print(add_with_factor(1, 4, 5, 6, factor=2))



