# Case Study 4 - Employee Payroll System
import datetime
import threading
import time


# Q1 - Employee class
class Employee:
    def __init__(self, emp_id, name, basic_salary, joining_date=None):
        self.emp_id = emp_id
        self.name = name
        self.set_salary(basic_salary)
        self.joining_date = joining_date or datetime.date.today()   # Q7

    # Q9 - class method as alternative constructor
    @classmethod
    def from_string(cls, data):
        emp_id, name, salary = data.split(",")
        return cls(int(emp_id), name.strip(), float(salary))

    # Q3 - getter / setter
    def get_salary(self):
        return self.__basic_salary

    def set_salary(self, salary):
        try:                                   # Q6
            salary = float(salary)
        except ValueError:
            raise ValueError(f"Salary '{salary}' is not a number")
        if salary < 0:
            raise ValueError("Salary cannot be negative")
        self.__basic_salary = salary

    # Q4 - business logic
    def gross_salary(self):
        basic = self.__basic_salary
        hra = basic * 0.20
        da = basic * 0.10
        pf = basic * 0.12
        return basic + hra + da - pf

    # Q7 - experience from datetime
    def experience_years(self):
        return (datetime.date.today() - self.joining_date).days // 365

    # Q2 - display
    def display(self):
        print(f"{self.emp_id} | {self.name:<8} | Basic: {self.get_salary():>9.2f} | "
              f"Gross: {self.gross_salary():>9.2f} | Exp: {self.experience_years()} yrs")


# Q8 - inheritance + overriding
class Manager(Employee):
    def __init__(self, emp_id, name, basic_salary, team_size, joining_date=None):
        super().__init__(emp_id, name, basic_salary, joining_date)
        self.team_size = team_size

    def gross_salary(self):                    # overridden
        bonus = self.team_size * 1000          # Rs. 1000 per team member
        return super().gross_salary() + bonus


# Q5 - container class
class Company:
    def __init__(self, name):
        self.name = name
        self.employees = []

    def add_employee(self, emp):
        self.employees.append(emp)

    def highest_paid(self):
        return max(self.employees, key=lambda e: e.gross_salary())

    def total_payroll(self):
        return sum(e.gross_salary() for e in self.employees)

    def display_all(self):
        print(f"\n--- {self.name} ---")
        for e in self.employees:
            e.display()


# Q10 - one thread per employee
print_lock = threading.Lock()


def generate_payslip(emp):
    time.sleep(1)
    with print_lock:                           # stops threads printing on the same line
        print(f"Payslip ready: {emp.name} -> Rs. {emp.gross_salary():.2f}")


# ---------------- Main ----------------
company = Company("TechSoft Pvt Ltd")
company.add_employee(Employee(101, "Amit", 40000, datetime.date(2020, 6, 1)))
company.add_employee(Employee.from_string("102,Neha,50000"))               # Q9
company.add_employee(Manager(103, "Rohan", 70000, 5, datetime.date(2016, 1, 10)))
company.display_all()

# Q6 - invalid salary
for bad in ("abc", -5000):
    try:
        Employee(104, "Test", bad)
    except ValueError as e:
        print("Error:", e)

top = company.highest_paid()
print(f"\nHighest paid: {top.name} (Rs. {top.gross_salary():.2f})")
print(f"Total payroll: Rs. {company.total_payroll():.2f}")

print("\nGenerating payslips...")
threads = [threading.Thread(target=generate_payslip, args=(e,)) for e in company.employees]
for t in threads:
    t.start()
for t in threads:
    t.join()
print("All payslips generated.")
