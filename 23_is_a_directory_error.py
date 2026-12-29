# Business Purpose: Reading a company report file from disk.
# Error Explained: IsADirectoryError occurs when attempting to open a directory path as a regular file.

file = None

try:
    # Main business operation: try opening the current directory "." as a file
    file = open(".", "r")
    content = file.read()
    print(content)

except IsADirectoryError as e:
    print(f"Error: {e}")
    print("Provide a report file path instead of a directory path.")

else:
    print("Company report read successfully.")

finally:
    if file is not None:
        file.close()
    print("Company report reading operation completed.")
