# lambda_functions.py

# Lambda function to add two numbers
add = lambda a, b: a + b
print("Addition:", add(10, 20))

# Lambda function to multiply two numbers
multiply = lambda a, b: a * b
print("Multiplication:", multiply(5, 6))

# Using lambda with sorted()
numbers = [5, 2, 8, 1, 9]

sorted_numbers = sorted(numbers, key=lambda x: x)

print("Sorted List:", sorted_numbers)

# Using filter() with lambda
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

even_numbers = list(filter(lambda x: x % 2 == 0, numbers))

print("Even Numbers:", even_numbers)

# Using map() with lambda
squared_numbers = list(map(lambda x: x * x, numbers))

print("Squared Numbers:", squared_numbers)