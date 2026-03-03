# 1. "Count characters in your string" (6 kyu) — ПРОСТАЯ
# Задача: Создать словарь, который подсчитывает все символы в строке
# count("aba") → {"a": 2, "b": 1}
# count("") → {}

# def count(s):
#     s = s.lower()
#     counts = {}
#     for letter in s:
#         if letter.islower():
#             counts[letter] = counts.get(letter, 0) + 1
#     return counts
#
# print(count('AGGAGH'))



# 2. "Who likes it?" (6 kyu) — ПОПУЛЯРНАЯ
# Задача: Создать текст как в Facebook для лайков
# likes([]) → "no one likes this"
# likes(["Peter"]) → "Peter likes this"
# likes(["Jacob", "Alex"]) → "Jacob and Alex like this"
# likes(["Max", "John", "Mark"]) → "Max, John and Mark like this"
# likes(["Alex", "Jacob", "Mark", "Max"]) → "Alex, Jacob and 2 others like this"





# def likes(names):
#     n = len(names)
#
#     if n == 0:
#         return 'no one likes this'
#     elif n == 1:
#         return f"{names[0]} likes this"
#     elif n == 2:
#         return f"{names[0]} and {names[1]} likes this"
#     else:
#         # Индексы 0, 1 и подсчет остальных
#         return f"{names[0]}, {names[1]} and {n - 2} others like this"
# print(likes([]))
# print(likes(["Peter"]))
# print(likes(["Jacob", "Alex"]))
# print(likes(["Max", "John", "Mark"]))
# print(likes(["Alex", "Jacob", "Mark", "Max"]))


# 3. "Array.diff" (6 kyu) — АЛГОРИТМИЧЕСКАЯ
# Задача: Удалить из первого массива все значения, которые есть во втором
# array_diff([1,2,2,2,3],[2]) → [1,3]

# def array_diff(a, b):








# 4. "Find the unique number" (6 kyu) — ИНТЕРЕСНАЯ

# Задача: Найти уникальное число в массиве (все одинаковые, кроме одного)
# find_uniq([ 1, 1, 1, 2, 1, 1 ]) → 2
# find_uniq([ 0, 0, 0.55, 0, 0 ]) → 0.55

# def find_uniq(arr):
#     unique = [x for x in arr if arr.count(x) == 1]
#     return unique

def find_uniq(arr):
    counts = {}
    # Считаем количество каждого числа
    for x in arr:
        counts[x] = counts.get(x, 0) + 1

    # Находим число, которое встретилось 1 раз
    for x in counts:
        if counts[x] == 1:
            return x


print(find_uniq([1, 1, 1, 2, 1, 1]))  # 2


# print(find_uniq([1, 1, 1, 2, 1, 1]))
# print(find_uniq([ 0, 0, 0.55, 0, 0 ]))

