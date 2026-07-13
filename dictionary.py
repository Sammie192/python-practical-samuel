# dictionary.py

# Creating a dictionary
student = {
    "name": "Samuel",
    "age": 21,
    "course": "Computer Science",
    "grade": "A"
}

# Display the dictionary
print("Student Details:")
print(student)

# Accessing values
print("Name:", student["name"])
print("Age:", student["age"])
print("Course:", student["course"])
print("Grade:", student["grade"])

# Updating values
student["grade"] = "A+"
student["age"] = 22

print("\nUpdated Student Details:")
print(student)