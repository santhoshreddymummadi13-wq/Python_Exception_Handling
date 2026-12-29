# Business Purpose: Validating employee salary before payroll processing.
# Error Explained: AssertionError occurs when an assert condition evaluates to False.

salary = -5000

try:
    # Main business operation: ensure salary is a positive amount
    assert salary > 0, "Salary must be greater than zero."
    print(f"Validated salary: {salary}")

except AssertionError as e:
    print(f"Error: {e}")
    print("Payroll cannot proceed with a zero or negative salary.")

else:
    print("Salary validation completed successfully.")

finally:
    print("Salary validation operation completed.")
