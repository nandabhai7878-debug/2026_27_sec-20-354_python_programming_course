class Addition:
    def __init__(self, value):
        self.value = value

    def __add__(self, other):
        return self.value + other.value

a = Addition(10)
b = Addition(20)

result = a + b

print("Sum:", result)