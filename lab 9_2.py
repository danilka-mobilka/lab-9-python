#main.py
# Основной сценарий использования module.py
from sys import path
path.append('../modules')  # Добавляем путь к модулям

import module

# Тестирование функций из module.py
zeroes = [0 for i in range(5)]
ones = [1 for i in range(5)]

print(module.sum1(zeroes))
print(module.prod1(ones))
print("Counter value:", module.counter)

# Альтернативный способ импорта
from module import sum1, prod1

zeroes2 = [0 for i in range(3)]
ones2 = [1 for i in range(3)]
print(sum1(zeroes2))
print(prod1(ones2))

# Вывод __name__
print("Name in main:", __name__)


#module.py
#!/usr/bin/env python3
""" module.py - an example of a Python module """

__counter = 0

def sum1(the_list):
    """Calculate the sum of elements in a list"""
    global __counter
    __counter += 1
    the_sum = 0
    for element in the_list:
        the_sum += element
    return the_sum

def prod1(the_list):
    """Calculate the product of elements in a list"""
    global __counter
    __counter += 1
    prod = 1
    for element in the_list:
        prod *= element
    return prod

if __name__ == "__main__":
    print("I prefer to be a module, but I can do some tests for you.")
    my_list = [i+1 for i in range(5)]
    print(sum1(my_list) == 15)
    print(prod1(my_list) == 120)
else:
    print("I like to be a module")

# ƒополнительна€ переменна€ counter из других примеров
counter = 0