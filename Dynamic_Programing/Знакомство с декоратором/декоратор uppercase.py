# Перед вами декоратор uppercase , который преобразует к заглавному регистру все буквы
# результата оригинальной функции
# Ваша задача задекорировать функцию calculate_tax декоратором uppercase, чтобы в трех принтах мы уже увидели
# результат задекорированной функции.


# Sample Input:
# print(calculate_tax("Ivan", 5000, 25))
# print(calculate_tax("vaSilIy", 15000, 30))
# print(calculate_tax("depardieu", 215000, 40))
# Sample Output:
# IVAN ДОЛЖЕН ЗАПЛАТИТЬ НАЛОГ 1250.0$
# VASILIY ДОЛЖЕН ЗАПЛАТИТЬ НАЛОГ 4500.0$
# DEPARDIEU ДОЛЖЕН ЗАПЛАТИТЬ НАЛОГ 86000.0$


def upper(func):
    def wrapper(*args, **kwargs):
        original = func(*args, **kwargs)
        return original.upper()
    return wrapper


@upper
def calculate_tax(name, income, tax):
    tax = income - tax * income / 100
    return f"{name} ДОЛЖЕН ЗАПЛАТИТЬ НАЛОГ {tax}"



print(calculate_tax("Ivan", 5000, 25))
print(calculate_tax("vaSilIy", 15000, 30))
print(calculate_tax("depardieu", 215000, 40))


