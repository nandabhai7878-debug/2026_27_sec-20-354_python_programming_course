# Create a subject-marks dictionary
subjects = {
    "Python": 90,
    "Java": 85,
    "C": 80,
    "DBMS": 95
}

# Print keys
print("Keys:")
for key in subjects:
    print(key)

# Print values
print("\nValues:")
for value in subjects.values():
    print(value)

# Print items
print("\nItems:")
for key, value in subjects.items():
    print(key, ":", value)