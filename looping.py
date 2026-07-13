# looping.py

# Example 1: Print numbers from 1 to 20
print("Numbers from 1 to 20:")

for number in range(1, 21):
    print(number)


# Example 2: Multiplication Table
num = int(input("\nEnter a number: "))

print("\nMultiplication Table")

for i in range(1, 11):
    print(num, "x", i, "=", num * i)


# Example 3: Sum of numbers from 1 to 100
sum = 0
count = 1

while count <= 100:
    sum = sum + count
    count += 1

print("\nSum of numbers from 1 to 100 =", sum)


# Example 4: Even numbers from 1 to 50
print("\nEven numbers from 1 to 50:")

for number in range(2, 51, 2):
    print(number)