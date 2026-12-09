def lucky(number):
    text = str(number)

    if len(text) != 6:
        print("Нужно шестизначное число")
        return False

    left = int(text[0]) + int(text[1]) + int(text[2])
    right = int(text[3]) + int(text[4]) + int(text[5])

    if left == right:
        return True
    else:
        return False


print(lucky(123420))
print(lucky(123456))
