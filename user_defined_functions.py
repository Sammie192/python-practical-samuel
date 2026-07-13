# user_defined_functions.py

# Function to add two numbers
def add_numbers(a, b):
    print("Sum =", a + b)

# Function to calculate area of a rectangle
def rectangle_area(length, width):
    area = length * width
    print("Area =", area)

# Function to check if a number is prime
def is_prime(n):
    if n <= 1:
        print(n, "is not a prime number")
        return

    for i in range(2, n):
        if n % i == 0:
            print(n, "is not a prime number")
            return

    print(n, "is a prime number")

# Function to calculate factorial
def factorial(n):
    result = 1

    for i in range(1, n + 1):
        result *= i

    print("Factorial =", result)

# Function to display student details
def student_details(name, admission, course):
    print("\nStudent Details")
    print("Name:", name)
    print("Admission Number:", admission)
    print("Course:", course)

# Calling the functions
add_numbers(10, 20)

rectangle_area(8, 5)

is_prime(13)

factorial(5)

student_details("Samuel", "T006/304010/2024", "Computer Science")