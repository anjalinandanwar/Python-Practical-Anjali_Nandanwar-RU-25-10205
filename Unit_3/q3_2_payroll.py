"""
Name: Anjali Nandanwar
Roll Number: RU-25-10205
Unit: 3
Question Number: 3.2
"""


class Employee:
    def __init__(self, emp_id: str, name: str, department: str, base_salary: float):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.base_salary = base_salary

    def calculate_salary(self) -> float:
        return self.base_salary

    def display_info(self) -> str:
        return f"[{self.emp_id}] {self.name} ({self.department}) -> ₹{self.calculate_salary():.2f}"


class FullTimeEmployee(Employee):
    def __init__(self, emp_id: str, name: str, department: str, base_salary: float, hra: float, da: float, bonus: float):
        super().__init__(emp_id, name, department, base_salary)
        self.hra = hra
        self.da = da
        self.bonus = bonus

    def calculate_salary(self) -> float:
        return self.base_salary + self.hra + self.da + self.bonus


class PartTimeEmployee(Employee):
    def __init__(self, emp_id: str, name: str, department: str, hourly_rate: float, hours_worked: float):
        super().__init__(emp_id, name, department, 0.0)
        self.hourly_rate = hourly_rate
        self.hours_worked = hours_worked

    def calculate_salary(self) -> float:
        return self.hourly_rate * self.hours_worked


class Intern(Employee):
    def __init__(self, emp_id: str, name: str, department: str, stipend: float, attendance_factor: float):
        super().__init__(emp_id, name, department, stipend)
        self.attendance_factor = attendance_factor

    def calculate_salary(self) -> float:
        return self.base_salary * self.attendance_factor


def main() -> None:
    employees: list[Employee] = [
        FullTimeEmployee("E01", "Ananya Rao", "CSE", 45000, 9000, 4500, 3000),
        PartTimeEmployee("E02", "Rohan Verma", "Library", 350, 60),
        Intern("E03", "Meera Nair", "Lab", 15000, 0.9),
    ]

    print("=== University Monthly Payroll Report ===")
    total_expenditure = 0.0
    for emp in employees:
        pay = emp.calculate_salary()
        total_expenditure += pay
        print(emp.display_info())
    print(f"Total Monthly Expenditure: ₹{total_expenditure:.2f}")


if __name__ == "__main__":
    main()