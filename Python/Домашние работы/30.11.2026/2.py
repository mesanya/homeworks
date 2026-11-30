def show_even(start, end):
    for num in range(start + 1, end):
        if num % 2 == 0:
            print(num, end=" ")

a = int(input("Введите меньшее число: "))
b = int(input("Введите большее число: "))

show_even(a, b)
