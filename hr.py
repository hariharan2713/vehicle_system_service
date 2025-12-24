import os
from openpyxl import Workbook, load_workbook

# ---------------- LOGIN SYSTEM ---------------- #

def login():
    USERNAME = "admin"
    PASSWORD = "admin123"

    for attempt in range(3):
        user = input("Username: ")
        pwd = input("Password: ")

        if user == USERNAME and pwd == PASSWORD:
            print("Login successful.\n")
            return True
        else:
            print("Invalid credentials.\n")

    print("Too many failed attempts. Access denied.")
    return False


# ---------------- EMPLOYEE CLASS ---------------- #

class Employee:
    def __init__(self, emp_id, name, designation, basic):
        self.emp_id = emp_id
        self.name = name
        self.designation = designation
        self.basic = basic

    def calculate_salary(self):
        self.hra = self.basic * 0.20
        self.da = self.basic * 0.10
        self.medical = 2000
        self.special = 1500

        self.pf = self.basic * 0.12
        self.prof_tax = 200
        self.income_tax = self.calculate_tax() / 12

        self.gross = self.basic + self.hra + self.da + self.medical + self.special
        self.deductions = self.pf - self.prof_tax - self.income_tax
        self.net = self.gross - self.deductions

    def calculate_tax(self):
        annual = self.basic * 12
        if annual <= 250000:
            return 0
        elif annual <= 500000:
            return annual * 0.05
        elif annual <= 1000000:
            return annual * 0.20
        else:
            return annual * 0.30


# ---------------- PAYROLL SYSTEM ---------------- #

class PayrollSystem:
    def __init__(self):
        self.employees = []
        self.excel_file = "salary_report.xlsx"

    def add_employee(self):
        emp_id = input("Employee ID: ")
        name = input("Name: ")
        desig = input("Designation: ")
        basic = float(input("Basic Salary: "))

        emp = Employee(emp_id, name, desig, basic)
        emp.calculate_salary()
        self.employees.append(emp)

        print("Employee added successfully.")

    def export_to_excel(self):
        if os.path.exists(self.excel_file):
            wb = load_workbook(self.excel_file)
            ws = wb.active
        else:
            wb = Workbook()
            ws = wb.active
            ws.append([
                "Emp ID", "Name", "Designation",
                "Basic", "Gross", "Deductions", "Net Salary"
            ])

        for emp in self.employees:
            ws.append([
                emp.emp_id, emp.name, emp.designation,
                emp.basic, emp.gross, emp.deductions, emp.net
            ])

        wb.save(self.excel_file)
        print(f"Salary data exported to {self.excel_file}")

    def generate_salary_slip(self):
        emp_id = input("Enter Employee ID: ")
        for emp in self.employees:
            if emp.emp_id == emp_id:
                self.print_slip(emp)
                return
        print("Employee not found.")

    def print_slip(self, emp):
        print("\n------ SALARY SLIP ------")
        print(f"ID          : {emp.emp_id}")
        print(f"Name        : {emp.name}")
        print(f"Designation : {emp.designation}")
        print("-------------------------")
        print(f"Basic       : {emp.basic}")
        print(f"Gross       : {emp.gross}")
        print(f"Deductions  : {emp.deductions}")
        print(f"Net Salary  : {emp.net}")

    def menu(self):
        while True:
            print("\n--- PAYROLL MENU ---")
            print("1. Add Employee")
            print("2. Generate Salary Slip")
            print("3. Export to Excel")
            print("4. Exit")

            choice = input("Choice: ")

            if choice == "1":
                self.add_employee()
            elif choice == "2":
                self.generate_salary_slip()
            elif choice == "3":
                self.export_to_excel()
            elif choice == "4":
                break
            else:
                print("Invalid choice.")


# ---------------- MAIN ---------------- #

if __name__ == "__main__":
    if login():
        system = PayrollSystem()
        system.menu()
