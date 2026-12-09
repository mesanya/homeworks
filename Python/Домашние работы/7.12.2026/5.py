def total(a, b):
    if a > b:
        a, b = b, a

    summ = 0
    number = a
    while number <= b:
        summ = summ + number
        number = number + 1

    return summ


print("Сумма чисел в диапазоне:", total(1, 10))
