def range_product(start, stop):
    if start > stop:
        start, stop = stop, start
    prod = 1
    for i in range(start, stop + 1):
        prod *= i
    return prod
result = range_product(1, 5)
print(result)

