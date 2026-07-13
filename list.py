# list.py

# Creating a list
fruits = ["Apple", "Banana", "Orange"]

print("Original List:", fruits)

# Adding an item
fruits.append("Mango")
print("After Adding:", fruits)

# Removing an item
fruits.remove("Banana")
print("After Removing:", fruits)

# Updating an item
fruits[1] = "Pineapple"
print("After Updating:", fruits)

# Looping through the list
print("Items in the list:")
for fruit in fruits:
    print(fruit)