# Name: Ritik Kumar Singh
# Roll Number: RU-25-11184
# Unit: 3
# Question Number: 3.2

class Employee:
    def __init__(self, emp_id, name, department, base_salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.base_salary = base_salary

    def calculate_salary(self):
        return self.base_salary

    def display_info(self):
        return (f"{self.emp_id} | {self.name} | {self.department} | "
                f"Monthly salary: Rs. {self.calculate_salary():.2f}")

class FullTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, base_salary, hra, da, bonus):
        super().__init__(emp_id, name, department, base_salary)
        self.hra, self.da, self.bonus = hra, da, bonus

    def calculate_salary(self):
        return self.base_salary + self.hra + self.da + self.bonus

class PartTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, hourly_rate, hours_worked):
        super().__init__(emp_id, name, department, 0)
        self.hourly_rate, self.hours_worked = hourly_rate, hours_worked

    def calculate_salary(self):
        return self.hourly_rate * self.hours_worked

class Intern(Employee):
    def __init__(self, emp_id, name, department, stipend, attendance_factor):
        super().__init__(emp_id, name, department, 0)
        self.stipend = stipend
        self.attendance_factor = max(0, min(attendance_factor, 1))

    def calculate_salary(self):
        return self.stipend * self.attendance_factor

employees = []
n = int(input("Number of employees: "))

for _ in range(n):
    print("\n1. Full-time  2. Part-time  3. Intern")
    kind = input("Employee type: ").strip()
    emp_id = input("Employee ID: ")
    name = input("Name: ")
    department = input("Department: ")

    if kind == "1":
        base = float(input("Base salary: "))
        hra = float(input("HRA: "))
        da = float(input("DA: "))
        bonus = float(input("Bonus: "))
        employees.append(FullTimeEmployee(emp_id, name, department, base, hra, da, bonus))
    elif kind == "2":
        rate = float(input("Hourly rate: "))
        hours = float(input("Hours worked: "))
        employees.append(PartTimeEmployee(emp_id, name, department, rate, hours))
    elif kind == "3":
        stipend = float(input("Fixed stipend: "))
        attendance = float(input("Attendance factor (0 to 1): "))
        employees.append(Intern(emp_id, name, department, stipend, attendance))
    else:
        print("Invalid type. Employee skipped.")

print("\n--- MONTHLY PAYROLL REPORT ---")
total = 0
for employee in employees:
    salary = employee.calculate_salary()
    total += salary
    print(employee.display_info())
print(f"Total monthly expenditure: Rs. {total:.2f}")
