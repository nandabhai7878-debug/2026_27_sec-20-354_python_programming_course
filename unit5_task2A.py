class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def display(self):
        print("Name:", self.name)
        print("Salary:", self.salary)

# Creating object
e1 = Employee("Krishna", 25000)

# Display details
e1.display()