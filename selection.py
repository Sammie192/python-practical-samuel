# selection.py


# Example 1: if statement
age = 20

if age >= 18:
    print("You are an adult.")


# Example 2: if...else statement
score = int(input("Enter your score: "))

if score >= 50:
    print("You passed.")
else:
    print("You failed.")


# Example 3: Even or Odd
number = int(input("Enter a number: "))

if number % 2 == 0:
    print("The number is even.")
else:
    print("The number is odd.")


# Example 4: if...elif...else
marks = int(input("Enter marks: "))

if marks >= 70:
    print("Grade A")
elif marks >= 60:
    print("Grade B")
elif marks >= 50:
    print("Grade C")
else:
    print("Grade D")

# Example 5: Largest of three numbers
num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))
num3 = int(input("Enter third number: "))

if num1 >= num2 and num1 >= num3:
    print("Largest number is:", num1)
elif num2 >= num1 and num2 >= num3:
    print("Largest number is:", num2)
else:
    print("Largest number is:", num3)