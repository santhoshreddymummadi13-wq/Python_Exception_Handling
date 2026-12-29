# Business Purpose: Product price validation before listing in the catalog.
# Error Explained: ValueError is raised when input is non-numeric or when business rules reject zero/negative prices.

try:
    # Main business operation: accept product price and validate business rule
    price = float(input("Enter product price: "))
    if price <= 0:
        raise ValueError("Product price must be greater than zero.")
    print(f"Validated product price: {price}")

except ValueError as e:
    print(f"Error: {e}")
    print("Please enter a valid positive number for the product price.")

else:
    print("Product price validation completed successfully.")

finally:
    print("Product price validation operation completed.")
