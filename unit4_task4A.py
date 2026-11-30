# Create a nested dictionary
students = {
    1: {"name": "Kishore", "marks": 85},
    2: {"name": "Rahul", "marks": 90},
    3: {"name": "Ravi", "marks": 78}
}

# Print student names and marks
for roll_no, details in students.items():
    print("Name:", details["name"])
    print("Marks:", details["marks"])
    print()