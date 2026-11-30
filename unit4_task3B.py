try:
    text = input("Enter a number: ")
    num = int(text)

except ValueError:
    print("Error: Invalid input. Please enter an integer.")

else:
    print("Square:", num ** 2)

finally:
    print("Program finished")