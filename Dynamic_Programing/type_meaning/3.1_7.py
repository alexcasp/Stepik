# Равные строки
# Напишите функцию is_strings_equal, которая принимает две строки в качестве аргументов и сравнивает их между собой.
# Строки считаются равными, если они имеют одинаковую длину и одинаковые символы в равном количестве вне зависимости
# от их расположения.
# Функция is_strings_equal должна вернуть True, если строки равны, в противном случае - False.

# Sample Input 1:
# print(is_strings_equal("leto", "etol"))
# Sample Output 1:
# True
# __________________________________________________________________________
# Sample Input 2:
# print(is_strings_equal("1212", "2131"))
# Sample Output 2:
# False

def is_strings_equal(s1, s2):
    if len(s1) != len(s2):
        return False

    sorted_s1 = ''.join(sorted(s1))
    sorted_s2 = ''.join(sorted(s2))

    return sorted_s1 == sorted_s2

print(is_strings_equal("leto", "etol"))     # True
print(is_strings_equal("1212", "2131"))    # False
print(is_strings_equal("qwerty", "rtyewq")) # True
print(is_strings_equal("aabc", "bcab"))     # False
print(is_strings_equal("aabcb", "bcaba"))  # True