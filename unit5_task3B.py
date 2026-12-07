class Parent:
    def display(self):
        print("This is Parent class")

class Child(Parent):
    def display(self):
        print("This is Child class")

# Creating object
obj = Child()

# Calling overridden method
obj.display()