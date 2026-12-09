def prime(number):
    if number < 2:
        return False

    divisor = 2
    while divisor < number:
        if number % divisor == 0:
            return False
        divisor = divisor + 1

    return True


print(prime(7))
print(prime(10))
