# Squares of numbers from 1 to 10
squares = [x**2 for x in range(1, 11)]
print("Squares from 1 to 10:", squares)

# Squares of even numbers from 1 to 10
even_squares = [x**2 for x in range(1, 11) if x % 2 == 0]
print("Squares of even numbers:", even_squares)