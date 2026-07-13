# class_variables.py

# Creating the Student class
class Student:

    # Class variable
    college = "Cooperative University College, Karen"

    # Constructor
    def __init__(self, name, course):
        # Instance variables
        self.name = name
        self.course = course

    # Display method
    def display(self):
        print("Name:", self.name)
        print("Course:", self.course)
        print("College:", Student.college)
        print()

# Creating objects
student1 = Student("Samuel", "Computer Science")
student2 = Student("Hirum", "Software Engineering")
student3 = Student("Stacy", "Information Technology")

# Display student details
student1.display()
student2.display()
student3.display()