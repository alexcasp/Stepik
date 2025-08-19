#========================================================== Фильтрация слов
# Напишите функцию filter_long_words, которая принимает список слов и целое число N и возвращает список слов,
# длина которых больше чем число N
#
# Sample Input 1:
# print(filter_long_words(['sister', 'arena', 'formal', 'arena', 'spill'], 5))
# Sample Output 1:
# ['sister', 'formal']
#__________________________________________________________________________________
# Sample Input 2:
# print(filter_long_words(['Python', 'stole', 'my', 'heart'], 4))
# Sample Output 2:
# ['Python', 'stole', 'heart']
#__________________________________________________________________________________

def filter_long_words(words, num):
    return [word for word in words if len(word) > num]


print(filter_long_words(['sister', 'arena', 'formal', 'arena', 'spill'], 5))