class Student:
    def __init__(self, name):
        self.__name = name

    # Getter method
    def get_name(self):
        return self.__name

    # Setter method
    def set_name(self, name):
        self.__name = name

s1 = Student("Krishna")

print("Name:", s1.get_name())

s1.set_name("Rahul")

print("Updated Name:", s1.get_name())