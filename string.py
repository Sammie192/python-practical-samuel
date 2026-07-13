# string.py

# Creating string variables
first_name = "Samuel"
last_name = "Mungai"

# String concatenation
full_name = first_name + " " + last_name

print("Full Name:", full_name)

# String formatting
print("First character:", full_name[0])
print("Last character:", full_name[-1])

# String slicing
print("First 6 characters:", full_name[0:6])
print("Last name:", full_name[7:12])

#String methods
print("Uppercase:", full_name.upper())
print("Lowercase:", full_name.lower())
print("Replace:", full_name.replace("Samuel", "Sam"))
print("Split:", full_name.split())