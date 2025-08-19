# Проверка регистрации
#
# Напишите функцию register_check, которая проверяет сколько человек успешно прошло регистрацию на мероприятие.
# Функция принимает словарь в качестве параметра, состоящий из имен людей(ключи) и результатов регистрации(значения ключа).
# Если человек успешно прошел регистрацию, то в словаре напротив его имени хранится значение «yes», иначе «no».
# Функция register_check должна возвращать количество только тех людей, кто успешно зарегистрировался.
#
# Sample Input 1:
# people = {'Igor': 'yes', 'Stas': 'no', 'Peter': 'no', 'Mary': 'yes'}
# print(register_check(people))
# Sample Output 1:
# 2
# _________________________________________________________________________________________
# Sample Input 2:
# people = {'Igor': 'no', 'Vasya': 'no', 'Peter': 'no', 'Mary': 'no'}
# print(register_check(people))
# Sample Output 2:
# 0
# _________________________________________________________________________________________
def register_check(setx):
    count = 0
    for i, v in setx.items():
        # print(i, v)
        if v == 'yes':
            count += 1
    return count


people = {'Igor': 'yes', 'Stas': 'no', 'Peter': 'no', 'Mary': 'yes'}
print(register_check(people))