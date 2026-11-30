import datetime as d
import grade as g
import threading
import time

class Student:
    def __init__(self,rno,name):
        self.rno = rno
        self.name = name
        self.__marks = 0
        self.admissionDate = d.date.today()
    
    def get_marks(self):
        return self.__marks
    
    def set_marks(self,marks):
        try:
            if marks <0 or marks>100:
                raise ValueError("Marks should be between 0 and 100")
        except ValueError as e:
            print("Error: ",e)
        else:
            self.__marks = marks
            
    def calculate_Grade(self):
        return g.get_grade(self.__marks)
    
    def displayDetails(self):
        print("\nRoll no: ",self.rno)
        print("Name: ",self.name)
        print("Admission Date: ",self.admissionDate)
        print("Marks: ",self.get_marks())
        print("Grade: ",self.calculate_Grade())

class MeritStudent(Student):
    
    def __init__(self,rno,name,bonus):
        super().__init__(rno,name)
        self.bonus = bonus
    
    def calculate_Grade(self):
        total = self.bonus + self.get_marks()
        if total>=80:
            return "Merit A Student"
        return super().calculate_Grade()

    def displayDetails(self):
        super().displayDetails()
        print("Bonus Marks: ",self.bonus)

        
def generate_Report(student):
    print("Generating Report for student:",student.name)
    time.sleep(2)
    student.displayDetails()
    print("Report generated for student:",student.name,"\n")

        


s1 = Student(1,"Virat")
s1.set_marks(120)
s1.set_marks(70)
# s1.displayDetails()

m1 = MeritStudent(2,"Siraj",10)
m1.set_marks(65)


t1 = threading.Thread(target=generate_Report,args=(s1,))
t2 = threading.Thread(target=generate_Report, args =(m1,))
t1.start()
t1.join()

t2.start()
t2.join()