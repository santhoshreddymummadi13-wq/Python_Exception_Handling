# Business Purpose: Employee records stored as an immutable tuple.
# Error Explained: AttributeError occurs because tuples do not have an append() method.

employees = ("Rahul", "Priya", "Amit")

try:
    # Main business operation: mistakenly try to append a new employee to a tuple
    employees.append("Sneha")
    print(f"Updated employees: {employees}")

except AttributeError as e:
    print(f"Error: {e}")
    print("Tuples are immutable and do not support the append() method.")

else:
    print("Employee record update completed successfully.")

finally:
    print("Employee records operation completed.")
