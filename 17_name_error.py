# Business Purpose: Generating an employee report with employee details.
# Error Explained: NameError occurs when referencing a variable that has not been defined.

try:
    # Main business operation: print an undefined variable employee_name
    print(f"Employee Report - Name: {employee_name}")

except NameError as e:
    print(f"Error: {e}")
    print("Define the variable 'employee_name' before generating the report.")

else:
    print("Employee report generated successfully.")

finally:
    print("Employee report operation completed.")
