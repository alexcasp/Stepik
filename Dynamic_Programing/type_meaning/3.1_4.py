#======================================== Количество високосных лет
# Напишите функцию count_leap_years, которая принимает два года y1 и y2, причем y1 <= y2, и возвращает количество високосных лет
# в промежутке от y1 включительно до  y2 не включительно.
#
# При реализации функции count_leap_years используйте ранее созданную функцию is_leap.
#
# Напишите только определения необходимых функций.
# Sample Input 1:
# print(count_leap_years(2000, 2018))
# Sample Output 1:
# 5
# _____________________________________
# Sample Input 2:
# print(count_leap_years(2015, 2020))
# Sample Output 2:
# 1
# _____________________________________
def count_leap_years(f_year, s_year):
    count = 0
    for year in range(f_year, s_year):
        if year % 4 == 0 and year % 100 != 0 or year % 400 == 0:
            count += 1
    return count


count_leap_years(2000,2018)