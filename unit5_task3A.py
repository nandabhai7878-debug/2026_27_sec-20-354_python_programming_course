class Student:
    school = "ABC School"

    def instance_method(self):
        print("Instance Method")

    @classmethod
    def class_method(cls):
        print("Class Method")
        print("School:", cls.school)

    @staticmethod
    def static_method():
        print("Static Method")

# Creating object
s1 = Student()

# Calling methods
s1.instance_method()
Student.class_method()
Student.static_method()