# Multiple Inheritance
class Father:
    def father(self):
        print("Father class")

class Mother:
    def mother(self):
        print("Mother class")

class Child(Father, Mother):
    def child(self):
        print("Child class")

obj = Child()
obj.father()
obj.mother()
obj.child()

# Multilevel Inheritance
class A:
    def show(self):
        print("Class A")

class B(A):
    def display(self):
        print("Class B")

class C(B):
    def print_data(self):
        print("Class C")

obj2 = C()
obj2.show()
obj2.display()
obj2.print_data()