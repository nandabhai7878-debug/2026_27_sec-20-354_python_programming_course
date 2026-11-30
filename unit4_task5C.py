# Read the file
with open("sample.txt", "r") as file:
    content = file.read()

# Replace Python with Java
content = content.replace("Python", "Java")

# Write the updated content
with open("sample.txt", "w") as file:
    file.write(content)

print("Word replaced successfully.")