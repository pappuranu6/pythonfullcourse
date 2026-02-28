numbers = [1, 2, 3, 4, 5]
squares = [y for x in numbers if (y := x*x) > 5]
print(squares)