import random


def random_number(a, b):
    return random.randint(a, b)


def random_list(count, start=1, end=100):
    numbers = []
    for i in range(count):
        numbers.append(random.randint(start, end))
    return numbers


def shuffle_list(numbers):
    random.shuffle(numbers)
    return numbers
