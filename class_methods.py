# class_methods.py

# Creating the Student class
class Student:

    # Constructor
    def __init__(self, name, admission_number, course, marks):
        self.name = name
        self.admission_number = admission_number
        self.course = course
        self.marks = marks

    # Method to display student information
    def display(self):
        print("Student Information")
        print("Name:", self.name)
        print("Admission Number:", self.admission_number)
        print("Course:", self.course)
        print("Marks:", self.marks)

    # Method to update the course
    def update_course(self, new_course):
        self.course = new_course
        print("\nCourse updated successfully.")

    # Method to check if the student passed
    def check_pass(self):
        if self.marks >= 50:
            print("Result: Pass")
        else:
            print("Result: Fail")


# Creating a student object
student1 = Student("Samuel", "T006/304010/2024", "Computer Science", 75)

# Display original details
student1.display()

# Update course
student1.update_course("Software Engineering")

# Display updated details
print("\nUpdated Student Information")
student1.display()

# Check pass or fail
student1.check_pass()