# Create a sample dictionary
student = {
    "name": "Kishore",
    "age": 20,
    "course": "Python"
}

# keys()
print("Keys:", student.keys())

# values()
print("Values:", student.values())

# items()
print("Items:", student.items())

# get()
print("Name:", student.get("name"))

# update()
student.update({"age": 21})
print("After update:", student)

# pop()
student.pop("course")
print("After pop:", student)