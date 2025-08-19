# Почините программу, чтобы функция print_values смогла отработать и вывести приветствия на экран
# Sample Input:
# Sample Output:
# Hello Aloha Bonjour


def print_values(one, two, three):
    print(one, two, three)


words = 'Hello', 'Aloha', 'Bonjour'
print_values(*words)