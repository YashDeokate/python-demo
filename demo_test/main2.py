# Create an Employee class with a constructor to store employee ID and name.
# Create an employee object and display its details.
# Add a getter and setter for the employee’s salary.
# Create a method to calculate a bonus:- Salary of 80,000 or more: 20% bonus
# - Salary of 50,000 or more: 10% bonus
# - Otherwise: 5% bonus
# Create a Department class that stores multiple employees.
# Handle invalid salary values using exception handling. Salary must not be negative.
# Use the datetime module to store each employee’s joining date.
# Create a separate bonus.py module for bonus calculation and import it into the main program.
# Create a Manager class that inherits from Employee and overrides the bonus calculation method. Managers receive an extra 5% bonus.
# Create a thread to generate an employee report using sleep() and join().

import datetime
import threading
import time
class Employee:
    def __init__(self, emp_id, name):
        self.emp_id = emp_id
        self.name = name
        self.salary = 0
        self.joining_date = datetime.date.today()

    def display(self):
        print("Employee ID:", self.emp_id)
        print("Name:", self.name)
        print("Joining Date:", self.joining_date)

    def  getsalary(self):
        return self.__salary
    def setsalary(self,salary):
        try:
            if salary<=0:
                raise ValueError("Salary must not be negative")
            self.__salary = salary
        except ValueError as error:
            print(error)    

    def calculate_bonus(self):
        if self.salary >= 80000:
            return self.salary * 0.20
        elif self.salary >= 50000:
            return self.salary * 0.10
        else:
            return self.salary * 0.05
name = input("Enter employee name: ")
emp_id = int(input("Enter employee ID: "))
salary = float(input("Enter employee salary: "))
e1 = Employee(emp_id, name)
e1.display()
e1.calculate_bonus()


class Department:
    def __init__(self):
        self.employees = []

    def add_employee(self, employee):
        self.employees.append(employee)

    def display_employees(self):
        for employee in self.employees:
            employee.display()
            print("Salary:", employee.getsalary())
            print("Bonus:", employee.calculate_bonus())
            print()
            
class Manager(Employee):
    def calculate_bonus(self):
        base_bonus = super().calculate_bonus()
        return base_bonus + (self.salary * 0.05)
    
    def report(self):
        print("\nGenerating employee report")
        time.sleep(2)
        print("Employee report:")
        self.display()
        print("Salary:", self.getsalary())
        print("Bonus:", self.calculate_bonus())
        
    t=threading.Thread(target=report)
    t.start()
    t.join() 
        