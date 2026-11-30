# Open the file in read mode
file = open("sample.txt", "r")

# Read and display the content
content = file.read()
print("File Content:")
print(content)

# Close the file
file.close()