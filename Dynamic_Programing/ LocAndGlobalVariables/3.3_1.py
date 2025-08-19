#======================================================== Панграмма ли это?
# Панграмма — это предложение, которое содержит все буквы алфавита хотя бы один раз.
# В нашем задании мы будем рассматривать в качестве алфавита буквы английского языка.
# Тогда одним из примеров панграммы будет фраза «The quick brown fox jumps over the lazy dog».
# Ваша задача здесь — написать функцию is_pangram для проверки предложения на предмет того, является ли оно панграммой или нет.
# Для проверок внутри функции вы можете пользоваться глобальной переменной alpha.
# Символы, которые не являются буквами, необходимо игнорировать.
#
# Sample Input 1:
# print(is_pangram("The quick brown fox jumps over the lazy dog."))
# Sample Output 1:
# True
#______________________________________________________________________________________________________
# Sample Input 2:
# print(is_pangram("Obviously not a pangram"))
# Sample Output 2:
# False

alpha = 'abcdefghijklmnopqrstuvwxyz'

def is_pangram(sentence):
    sentence_letters = {char.lower() for char in sentence if char.isalpha()}
    return all(char in sentence_letters for char in alpha)

print(is_pangram("Obviously not a pangram"))