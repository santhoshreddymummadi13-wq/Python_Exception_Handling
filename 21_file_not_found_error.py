# Business Purpose: Reading employee records from an external report file.
# Error Explained: FileNotFoundError occurs when attempting to open a file that does not exist.

file = None

try:
    # Main business operation: open employees.txt in read mode
    file = open("employees.txt", "r")
    content = file.read()
    print(content)

except FileNotFoundError as e:
    print(f"Error: {e}")
    print("Ensure 'employees.txt' exists in the project folder before reading.")

else:
    print("Employee report file read successfully.")

finally:
    if file is not None:
        file.close()
    print("Employee report management operation completed.")
