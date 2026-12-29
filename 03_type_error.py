# Business Purpose: Employee salary calculation including bonus.
# Error Explained: TypeError occurs when an operation is applied to incompatible data types (int + str).

basic_salary = 30000
bonus = "5000"

try:
    # Main business operation: add basic salary and bonus
    total_salary = basic_salary + bonus
    print(f"Total employee salary: {total_salary}")

except TypeError as e:
    print(f"Error: {e}")
    print("Salary and bonus must both be numeric values before adding.")

else:
    print("Employee salary calculation completed successfully.")

finally:
    print("Employee salary calculation operation completed.")
