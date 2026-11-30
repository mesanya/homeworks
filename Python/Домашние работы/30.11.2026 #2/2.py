def sort_numbers(text):
    nums = []
    for x in text.split():
        nums.append(int(x))

    nums.sort()

    result = ""
    for x in nums:
        result += str(x) + " "
    return result.strip()


print(sort_numbers("15 3 42 -7 8 1"))
