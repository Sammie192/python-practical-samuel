# classes.py

# Creating the Student class
class Student:

    # Constructor
    def __init__(self, name, admission_number, course):
        self.name = name
        self.admission_number = admission_number
        self.course = course

    # Method to display student details
    def display(self):
        print("Name:", self.name)
        print("Admission Number:", self.admission_number)
        print("Course:", self.course)
        print()

# Creating Student objects
student1 = Student("Samuel", "T006/304010/2024", "Computer Science")
student2 = Student("John", "T006/304011/2024", "Software Engineering")
student3 = Student("Stacy", "T006/304012/2024", "Information Technology")

# Displaying information
student1.display()
student2.display()
student3.display()