# Задачи по теме словари из metanit
# Упражнение 1
# Создайте словарь, который хранит информацию о человеке. Допустим, человека зовут "Том", ему 39 лет, он работает в компание SuperCorp и в работе использует языки программирования Python и JavaScript. Сохраните всю эту информацию в словаре. Затем выведите эту информацию из словаря на консоль

# person = {
#     'name':'Tom',
#     'age': 39,
#     'company':'SuperCorp',
#     'IT_language':['Python, JaVaScripth']
# }

# print("name: ",person['name'])
# print("age:",person['age'])

# Упражнение 2

# people = [
#     {"name": "Tom", "age": 39, "company": "SuperCorp", "languages": ["Python", "JavaScript"]},
#     {"name": "Bob", "age": 43, "company": "BigCorp", "languages": ["Python", "C++", "C#"]},
#     {"name": "Sam", "age": 28, "company": "LittleCorp", "languages": ["Python", "Java"]}

# 1 option
# print('Name:', people[0]['name'])
# print('Last language:', people[0]['languages'][-1])
# print('Name:', people[1]['name'])
# print('Last language:', people[1]['languages'][-1])
# print('Name:', people[2]['name'])
# print('Last language:', people[2]['languages'][-1])

# 2 option
# for person in people:
#   print('Name:', person['name'])
#   print('Last language:', person['languages'][-1])








# ИИ
# Задание 1: Создай словарь от ИИ
# book = {"title": "Python для начинающих", "author":"Иван Петров", "year": 2023, "pages": 350}
#
# print(book)
#
#
# # Задание 2: Получи значения python
#
# print(book['title'])
# print(book['author'])
#
# print(book['year'])
# print(book['pages'])
# book['price'] = 25
# price = book.get('price')
# # print(book['price'])
# print(f'Цена: {price}')
#
#
#
# # Задание 3: Измени словарь
# print('После изменений ')
# book['year'] = 2024
# print(book['year'])
#
# book['language'] = 'русский'
# a = book.get('language')
# print(f'Язык: {a}')
#
# del book['pages']
# print("Обновлённая книга:", book)
#
#
# # Задание 4: Проверь наличие ключей
#
# if 'author' in book:
#     print("Автор указан")
#     print('Автор книги:', book['author'])
#
#
# if "isbn" not in book:
#     print("ISBN не указан")
#
# if 'year' in book:
#     print(f"Год издания: {book['year']}")

# ЗАДАЧИ ПО СЛОВАРЯМ (dict)
# Задача 1: Простой словарь


student = {
    'name': "Arsenii",
    'age': 18,
    'city': 'Moscow'

}
# Задача 2: Доступ к значениям
print(student['name'])

a = student.get('age')
print(f'Возраст студента: {a}')

# student['email'] = 'Не указан'
# print(f"email студента: {student['email']}")
email = student.get('email', 'Не указан')
print(f"email студента: {email}")

# Задача 3: Изменение словаря

# Измени возраст на +1 год
# Добавь ключ "language" со значением "Python"
# Удали ключ "city"
# Выведи обновлённый словарь


student['age'] = 19
student['language'] = 'python'
lang = student.get('language')
student.pop('city')
print('Обновленный словарь:', student)

print()
# Задача 4: Проверка ключей

# Напиши функцию check_keys(dictionary, keys_list),
# которая проверяет, есть ли все ключи из списка keys_list в словаре dictionary.
# Верни True если все есть, False если хотя бы одного нет.

def check_keys(dictionary, keys_list):
    for key in keys_list:
        if key not in dictionary:
            return False
    return True


print(check_keys(student, ["name", "age"]))  # True
print(check_keys(student, ["name", "email"]))  # False

print()
# Задача 5: Цикл по словарю
# Напиши функцию print_dict(dictionary),
# которая красиво выводит все пары ключ-значение словаря в формате: ключ: значение.
book = {"title": "Python", "author": "Иван", "year": 2023}

def print_dict(dictionary):
    for key, value in dictionary.items():
        print(f"{key}: {value}")
    return dictionary
print(print_dict(student))
print()
print(print_dict(book))


print()
# Задача 6: Подсчёт букв
# Напиши функцию count_letters(text),
# которая возвращает словарь, где ключи — буквы из текста,
# а значения — сколько раз каждая буква встречается. Игнорируй пробелы и регистр (приводи к нижнему).

def count_letters(text):
    text = text.lower()
    counts = {}
    for char in text:
        if char.isalpha():
            counts[char] = counts.get(char, 0) + 1
    return counts


print(count_letters("hello"))
# {'h': 1, 'e': 1, 'l': 2, 'o': 1}
print(count_letters("Hello World"))
# {'h': 1, 'e': 1, 'l': 3, 'o': 2, 'w': 1, 'r': 1, 'd': 1}


print()

# Задача 7: Объединение словарей
# Напиши функцию merge_dicts(dict1, dict2),
# которая объединяет два словаря. Если ключ есть в обоих, возьми значение из второго словаря.
# def merge_dicts(dict1, dict2):
#     merged = dict1 | dict2
#
#     return merged
#
#
# print(merge_dicts({"a": 1, "b": 2}, {"b": 3, "c": 4}))
#  {'a': 1, 'b': 3, 'c': 4}


# Задача 8: Поиск по значению
# Напиши функцию find_key_by_value(dictionary, value),
# которая находит первый ключ с заданным значением. Если значения нет, верни None.

def find_key_by_value(dictionary, value):
    for key, val in dictionary.items():
        if val == value:
            return key  # Как только нашли совпадение, возвращаем ключ
    return None





# colors = {"red": "#FF0000", "green": "#00FF00", "blue": "#0000FF"}
# print(find_key_by_value(colors, "#00FF00"))  # "green"
# print(find_key_by_value(colors, "#FFFFFF"))  # None




# Задача 9: Инвертированный словарь
def invert_dict(dictionary):
    result = {}
    for key, value in dictionary.items():
        result[value] = key
    return result

print('*'*100)

# Задача 10: Телефонная книга

phone_book = {}



def add_contact(book, name, phone):
    """Добавляет контакт в телефонную книгу"""
    book[name] = phone
    return book

print(add_contact(phone_book,'Анна Иванова', '8-999-123-45-67)'))
print(add_contact(phone_book, 'Виктор Сидоров', "8-903-555-44-33"))
print(add_contact(phone_book,"Борис Петров", "8-916-987-65-43"))

print()
def find_contact(book, name):
    """Находит номер по имени, возвращает номер или None"""
    return book.get(name, 'контакт не найден')

print(find_contact(phone_book,'Анна Иванова'))


print()

#
#
def show_all(book):
    for name, phone in book.items():
        print(f'{name}:{phone}')


show_all(phone_book)


print()
def remove_contact(book, name):
    """Удаляет контакт по имени"""
    if name in book:  # проверяем, существует ли контакт
        del book[name]
        print(f"Контакт '{name}' удалён")
    else:
        print(f"Контакт '{name}' не найден")

print(remove_contact(phone_book,'Анна Иванова'))



#
#
#
