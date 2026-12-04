def sort_numbers(numbers_str):
    words = numbers_str.split()

    numbers = []
    for item in words:
        numbers.append(int(item))

    numbers.sort()

    result_words = []
    for num in numbers:
        result_words.append(str(num))

    result = " ".join(result_words)
    return result


print(sort_numbers("15 3 42 -5 8"))
