def draw_square(size, symbol, is_filled):
    for row in range(size):
        if is_filled or row == 0 or row == size - 1:
            print(symbol * size)
        else:
            print(symbol + " " * (size - 2) + symbol)

draw_square(5, "*", True)
