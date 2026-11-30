# Easy (10 Marks) Q1. Create Student class with constructor (5). Roll No Name 
# Q2.Create object and display details (5) Moderate (25 Marks) 
# Q3. Implement Getter and Setter for Marks (5) 
# Q4. Calculate Grade using methods (5) 
# Q5. Create Department container class to store multiple students (5) 
# Q6. Handle invalid marks using Exception Handling (5) 
# Q7. Use datetime module to store admission date (5) Difficult (15 Marks)
# Q8. Create grade.py module and import it (5)
# Q9. Implement Student and MeritStudent inheritance and override grade calculation method (5) 
# Q10. Create thread for report generation using sleep() and join() (5)

# main.py

import datetime
import threading
import time
import grade


class Student:
    def __init__(self, roll_no, name):
        self.roll_no = roll_no
        self.name = name
        self.__marks = 0
        self.admission_date = datetime.date.today()

    def set_marks(self, marks):
        try:
            if marks < 0 or marks > 100:
                raise ValueError("Marks must be between 0 and 100!")
            self.__marks = marks
        except ValueError as e:
            print("Error:", e)

    def get_marks(self):
        return self.__marks

    def calculate_grade(self):
        return grade.get_grade(self.__marks)

    def display_details(self):
        print("\nstudent Details")
        print("roll no:", self.roll_no)
        print("name:", self.name)
        print("date:", self.admission_date)
        print("marks:", self.get_marks())
        print("grade:", self.calculate_grade())


def generate_report(student):
    print("\nGenerating report")
    time.sleep(2)
    student.display_details()
    print("Done")



s1 = Student(101, "Ram")

s1.set_marks(120)


s1.set_marks(85)

report_thread = threading.Thread(target=generate_report, args=(s1,))
report_thread.start()
report_thread.join()