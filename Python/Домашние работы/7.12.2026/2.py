def odds(a, b):
    if a > b:
        a, b = b, a

    number = a
    while number <= b:
        if number % 2 != 0:
            print(number)
        number = number + 1


odds(3, 15)
