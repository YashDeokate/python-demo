# Q1. Create an Employee class with a constructor that takes emp_id, name and salary. (4)
# Q2. Create 2 employee objects and display their details using a display() method. (4)
# Moderate (20 Marks)
# Q3. Make salary private. Write get_salary() and set_salary() methods. (4)
# Q4. Write a method annual_salary() that returns salary × 12. (4)
# Q5. Create a Company class that stores a list of employees,
#     with add_employee() and show_all() methods. (4)
# Q6. In set_salary(), if the salary is negative, raise an error, and handle it using try/except. (4)
# Q7. Use the datetime module to store each employee's joining date as today's date. (4)
# Difficult (12 Marks)
# Q8. Create a Manager class that inherits from Employee and 
#     adds a bonus attribute. Override annual_salary() to add the bonus. (4)
# Q9. Create a custom exception InvalidSalaryError and use it in Q6 instead of ValueError. (4)
# Q10. Create a thread that prints "Generating salary report...",
# waits 2 seconds using sleep(), then shows all employees. Use join(). (4)

import datetime
import time
import threading

class employee:
    def __init__(self,id,name,sal):
        self.id=id
        self.name=name
        self.__sal=0
        self.set_sal(sal)
        self.doj=datetime.date.today()
        
    def get_sal(self):
        return self.__sal
    def set_sal(self,sal):
        try:
            if sal<0:
                raise ValueError("sal cannot be -ve")
            self.__sal=sal
        except ValueError as e:
            print(e)
            
    def annual_sal(self):
        return self.__sal*12
    
    def display(self):
        print(f"ID:{self.id}|Name:{self.name}|sal:{self.get_sal()}|joined date:{self.doj}")
        print("Annual sal:",self.annual_sal())
# Q8. Create a Manager class that inherits from Employee and 
#     adds a bonus attribute. Override annual_salary() to add the bonus. (4)
class manager(employee):
    def __init__(self,id,name,sal,bonus):
        super().__init__(id,name,sal)
        self.bonus=bonus
        
    def annual_sal(self):
        return super().annual_sal()+self.bonus

class company:
    def __init__(self,name):
        self.name=name
        self.employees=[]
        
    def add_emp(self,emp):
        self.employees.append(emp)
    
    def show_all(self):
        print("company name:",self.name)
        for emp in self.employees:
            emp.display()
            print()
            
def gen_report(company):
    print("generating report:")
    time.sleep(2)
    company.show_all()
    print("done")
    
e1=employee(1,"yash",2000)
m1=manager(2,"rhi",3000,10000)

try:
    e1.set_sal(-3)
except ValueError as e:
    print(e)
    
c1=company("techsoft")
c1.add_emp(e1)
c1.add_emp(m1)

report_thread=threading.Thread(target=gen_report,args=(c1,))
report_thread.start()
report_thread.join()