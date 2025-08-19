# ================================================Самое длинное слово
# Напишите функцию find_longest_word_len, которая принимает список слов и возвращает длину самого длинного из них.
# Sample Input 1:
# print(find_longest_word_len(['hello', 'world', 'Python', 'reserve']))
# Sample Output 1:
# 7
#__________________________________________________________________________________________________________
# Sample Input 2:
# print(find_longest_word_len(['default', 'ghostwriter', 'bother', 'applaud', 'skate', 'way']))
# Sample Output 2:
# 11


def find_longest_word_len(words):
    a = []
    for word in words:
        return max(len(word) for word in words)


print(find_longest_word_len(['default', 'ghostwriter', 'bother', 'applaud', 'skate', 'way']))