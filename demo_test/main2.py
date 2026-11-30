import datetime
import threading
import time
import grade                                   # Q8 - importing custom module


# Q1 - Student class with constructor
class Student:
    def __init__(self, roll_no, name):
        self.roll_no = roll_no
        self.name = name
        self.__marks = 0
        self.admission_date = datetime.date.today()     # Q7 - datetime module

    # Q3 - Setter with Q6 exception handling
    def set_marks(self, marks):
        try:
            marks = float(marks)
            if marks < 0 or marks > 100:
                raise ValueError("Marks must be between 0 and 100!")
            self.__marks = marks
            return True
        except ValueError as e:
            print("Error:", e)
            return False

    # Q3 - Getter
    def get_marks(self):
        return self.__marks

    # Q4 - Grade calculation using method
    def calculate_grade(self):
        return grade.get_grade(self.get_marks())

    # Q2 - Display details
    def display_details(self):
        marks = self.get_marks()
        if marks == int(marks):
            marks = int(marks)
        print("\nStudent Details")
        print("Roll No       :", self.roll_no)
        print("Name          :", self.name)
        print("Admission Date:", self.admission_date.strftime("%d-%m-%Y"))
        print("Marks         :", marks)
        print("Grade         :", self.calculate_grade())


# Q9 - Inheritance and method overriding
class MeritStudent(Student):
    def calculate_grade(self):                  # overridden method
        base_grade = super().calculate_grade()
        if self.get_marks() >= 90:
            return base_grade + " (Distinction)"
        return base_grade


# Q5 - Department container class
class Department:
    def __init__(self, name):
        self.name = name
        self.students = []

    def add_student(self, student):
        self.students.append(student)

    def display_students(self):
        print("\n===== Department:", self.name, "=====")
        for student in self.students:
            student.display_details()


# Helper - keeps asking until valid marks are entered
def read_marks(student):
    while True:
        value = input(f"Enter marks for {student.name} (0-100): ")
        if student.set_marks(value):
            break


# Q10 - Thread for report generation
def generate_report(department):
    print("\nGenerating report...")
    time.sleep(2)
    department.display_students()
    print("\nReport generation done.")


# ---------------- Main Program ----------------
department = Department("Computer Science")

s1 = Student(101, "Ram")                       # Q2 - object creation
read_marks(s1)
department.add_student(s1)

s2 = MeritStudent(102, "Sita")
read_marks(s2)
department.add_student(s2)

report_thread = threading.Thread(target=generate_report, args=(department,))
report_thread.start()
print("Main thread waiting for report...")
report_thread.join()                           # Q10 - join()
print("Program finished.")