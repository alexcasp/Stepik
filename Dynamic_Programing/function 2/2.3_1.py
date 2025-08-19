# Напишите функцию count_words, которая принимает строку и подсчитывает количество слов в строке.
# Слова разделяются между собой пробелом.
# Функция count_words должна вернуть найденное количество слов в строке в качестве результата.
#
# В строках могут присутствовать незначащие пробелы с обеих сторон
#
# Sample Input 1:
#
# print(count_words('I like learn python'))
# Sample Output 1: 4


def count_words(let):
    words = let.split()
    return len(words)

count_words('I like learn python')