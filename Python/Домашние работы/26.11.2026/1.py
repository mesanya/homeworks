import random

list1 = [random.randint(1, 20) for _ in range(10)]
list2 = [random.randint(1, 20) for _ in range(10)]

print("Первый список:", list1)
print("Второй список:", list2)

comb = list1 + list2
print("Элементы обоих списков:", comb)

no_dup = []
for item in comb:
    if item not in no_dup:
        no_dup.append(item)
print("Без повторений:", no_dup)

common = []
for item in list1:
    if item in list2 and item not in common:
        common.append(item)
print("Общие элементы:", common)

unique = []
for item in list1:
    if item not in list2 and item not in unique:
        unique.append(item)
for item in list2:
    if item not in list1 and item not in unique:
        unique.append(item)
print("Уникальные элементы каждого списка:", unique)

min_max = [min(list1), max(list1), min(list2), max(list2)]
print("Мин и макс значения:", min_max)
