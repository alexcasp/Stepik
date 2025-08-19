# В этом задании вам нужно сделать функцию-замыкание count_calls, которая подсчитывает сколько раз она была вызвана.
# Особенность этого замыкания заключается в том, что количество вызовов должно храниться в атрибуте total_calls.
#
# Sample Input 1:
# counter = count_calls()
# counter()
# counter()
# print(counter.total_calls)
# counter()
# print(counter.total_calls)
# Sample Output 1:
# 2
# 3
# __________________________________________________________________________________________________________________
# Sample Input 2:
#
# counter1 = count_calls()
# counter2 = count_calls()
# counter1()
# print(counter1.total_calls, counter2.total_calls)
# counter1()
# counter2()
# print(counter1.total_calls, counter2.total_calls)
# counter2()
# counter2()
# print(counter1.total_calls, counter2.total_calls)
# Sample Output 2:
#
# 1 0
# 2 1
# 2 3
# __________________________________________________________________________________________________________________


def count_calls():
    calls = 0
    def inner():
        nonlocal calls
        calls += 1
        inner.total_calls = calls  # Здесь обновляем total_calls при каждом вызове
        return calls
    inner.total_calls = 0  # Инициализация total_calls
    return inner

counter = count_calls()
counter()
counter()
print(counter.total_calls)  # Вывод: 2
counter()
print(counter.total_calls)  # Вывод: 3