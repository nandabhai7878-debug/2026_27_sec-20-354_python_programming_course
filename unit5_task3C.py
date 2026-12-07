import os

# Create package
os.makedirs("mypackage", exist_ok=True)

# Create module1
with open("mypackage/add.py", "w") as f:
    f.write("def add(a, b):\n    return a + b\n")

# Create module2
with open("mypackage/subtract.py", "w") as f:
    f.write("def subtract(a, b):\n    return a - b\n")

# Create __init__.py
with open("mypackage/__init__.py", "w") as f:
    f.write("")

# Import modules
from mypackage import add, subtract

print("Addition:", add.add(10, 5))
print("Subtraction:", subtract.subtract(10, 5))