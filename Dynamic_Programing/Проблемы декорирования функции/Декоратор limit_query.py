from functools import wraps


def limit_query(func):
    count = 0
    @wraps(func)
    def wrapper(*args, **kwargs):
        nonlocal count
        if count >= 3:
            print("Вызвали больше 3 раз")
            return None
        else:
            count += 1
            result = func(*args, **kwargs)
            return result

    return wrapper




# Применяем декоратор
@limit_query
def add(a: int, b: int):
    return a + b

# Тестируем
print(add(4, 5))      # 9
print(add(5, 8))      # 13
print(add(9, 43))     # 52
print(add(10, 33))    # Лимит вызовов закончен, все 3 попытки израсходованы
                       # None
print(add.__name__)    # add