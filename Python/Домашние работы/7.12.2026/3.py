def line(length, direction, symbol):
    if direction == "горизонтальная":
        text = ""
        i = 0
        while i < length:
            text = text + symbol
            i = i + 1
        print(text)
    elif direction == "вертикальная":
        i = 0
        while i < length:
            print(symbol)
            i = i + 1
    else:
        print("Направление должно быть 'горизонтальная' или 'вертикальная'")


line(10, "горизонтальная", "*")
print()
line(5, "вертикальная", "-")
