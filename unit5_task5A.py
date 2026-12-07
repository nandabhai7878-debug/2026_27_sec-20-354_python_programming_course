class Employee:
    def __init__(self, salary):
        self.__salary = salary

    # Getter
    def get_salary(self):
        return self.__salary

    # Setter
    def set_salary(self, salary):
        self.__salary = salary

e1 = Employee(25000)

print("Salary:", e1.get_salary())

e1.set_salary(30000)

print("Updated Salary:", e1.get_salary())