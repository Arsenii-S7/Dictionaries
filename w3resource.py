# 1. Сортировка словаря по значению.
# Исходный словарь: {1: 2, 3: 4, 4: 3, 2: 1, 0: 0}
# Словарь в порядке возрастания значения: [(0, 0), (2, 1), (1, 2), (4, 3), (3, 4)]
# Словарь в порядке убывания значений: {3: 4, 4: 3, 1: 2, 2: 1, 0: 0}
# number123 = {1: 2, 3: 4, 4: 3, 2: 1, 0: 0}
#
# def sort_tuple_fun(dict, reverse = False):
#     sorted_items = sorted(dict.items(), key = lambda x: (x[1], x[0]), reverse=reverse)
#     return sorted_items
#
# print(sort_tuple_fun({1: 2, 3: 4, 4: 3, 2: 1, 0: 0}))
#
# def sort_tuple_fun(dict, reverse = False):
#     sorted_items = sorted(dict.items(), key=lambda x: (x[1], x[0]), reverse=reverse)
#     return sorted_items
#
# print(sort_tuple_fun({1: 2, 3: 4, 4: 3, 2: 1, 0: 0}, reverse = True))
# Сортируем:
# 1. Сначала по значению (x[1])
# 2. потом по ключу (x[0])




# 2. Добавить ключ к словарю
# d = {0: 10, 1: 20}
# print(d)
#
# def update_dict(dictionary, key, value):
#     dictionary.update({key: value})
#     return dictionary
# print(update_dict(d,2,30))

# 3. Объединенные словари
# Пример словаря:
# dic1={1:10, 2:20}
# dic2={3:30, 4:40}
# dic3={5:50,6:60}
# Ожидаемый результат: {1: 10, 2: 20, 3: 30, 4: 40, 5: 50, 6: 60}


# dic1.update(dic2)
# dic1.update(dic3)
# print(dic1)



# Create three dictionaries 'dic1', 'dic2', and 'dic3' with key-value pairs.
# dic1 = {1: 10, 2: 20}
# dic2 = {3: 30, 4: 40}
# dic3 = {5: 50, 6: 60}

# Create an empty dictionary 'dic4' that will store the combined key-value pairs from 'dic1', 'dic2', and 'dic3'.
# dic4 = {}

# Iterate through each dictionary ('dic1', 'dic2', and 'dic3') using a loop.
# for d in (dic1, dic2, dic3):
# Update 'dic4' by adding the key-value pairs from the current dictionary 'd'.
#     dic4.update(d)

# Print the combined dictionary 'dic4' containing all the key-value pairs from 'dic1', 'dic2', and 'dic3'.
# print(dic4)




# 4. Проверьте наличие ключа в словаре.
# Original dictionary elements:
# marks = {'Theodore': 19, 'Roxanne': 22, 'Mathew': 21, 'Betty': 20}
# # False
# def marks_fun(book, name):
#     if name in book:
#         return True
#     else:
#         return False
#
# print(marks_fun(marks, 'Th'))
#
#
# def marks_fun(book, name):
#     return name in book
# print(marks_fun(marks,'dee'))



# 5. Итерация по словарю с использованием циклов for.
# d = {'x': 10, 'y': 20, 'z': 30}
#
# for key, value in d.items():
#     print(f'{key}--{value}')



# 6. Создайте словарь чисел и их квадратов.
# Напишите скрипт на Python для генерации и вывода словаря, содержащего число (от 1 до n) в формате (x, x*x).
# Пример словаря (n = 5):
# Ожидаемый результат: {1: 1, 2: 4, 3: 9, 4: 16, 5: 25}


#

# d = {}
# n = 4
# d[n] = n**2
# result = d.get(n)
# print(f"{n}: {result}")



# def square_dic(n):
#     d = {}
#     for i in range(1,n+1):
#         d[i]=i**2
#     return d
# print(square_dic(6))


# 8. Объединение двух словарей Python
# d1 = {'a': 100, 'b': 200}

# Create the second dictionary 'd2' with key-value pairs.
# d2 = {'x': 300, 'y': 200}



# def update_func(di1,di2):
#     update_d = di1|di2
#     return update_d
# print(update_func(d1,d2))
# def update_inplace(di1, di2):
#     di1 |= di2  # di1 изменится навсегда
#     return di1
# print(update_func(d1,d2))
# Если вам нужно обновить первый словарь "на месте" (не создавая новый), можно использовать оператор |=



# 9. Итерация по словарям (альтернативный вариант)
d = {'Red': 1, 'Green': 2, 'Blue': 3}

# Iterate through the key-value pairs in the dictionary 'd' using a for loop.
# for color_key, value in d.items():
#     # Print the color name, 'corresponds to', and its corresponding numerical value.
#     print(color_key, 'corresponds to ', d[color_key])

# d[color_key] выводит значения под ключом color_key



# 10. Суммируйте все элементы словаря.
# Напишите программу на Python для суммирования всех элементов словаря.

my_dict = {'data1': 100, 'data2': -54, 'data3': 247}

def summa_dict(book):
    result = 0
    for value in book.values():

        result += value
    return result
print(summa_dict(my_dict))


def summa_dict(book):
    return sum(book.values())

my_dict = {'data1': 100, 'data2': -54, 'data3': 247}
print(summa_dict(my_dict)) # 293