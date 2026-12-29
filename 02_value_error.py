# Business Purpose: Customer registration age verification.
# Error Explained: ValueError occurs when int() receives text that cannot be converted to an integer.

try:
    # Main business operation: accept and convert customer age
    age = int(input("Enter customer age: "))
    print(f"Customer registered with age: {age}")

except ValueError as e:
    print(f"Error: {e}")
    print("Invalid age entered. Please enter a whole number.")

else:
    print("Customer registration age validation completed successfully.")

finally:
    print("Customer registration operation completed.")
