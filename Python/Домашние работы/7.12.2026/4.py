def maximum(a, b, c, d):
    result = a

    if b > result:
        result = b
    if c > result:
        result = c
    if d > result:
        result = d

    return result


print("Максимальное число:", maximum(5, 12, 3, 9))
