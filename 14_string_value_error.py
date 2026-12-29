# Business Purpose: Product search within an inventory availability message.
# Error Explained: ValueError occurs when str.index() cannot find the requested substring.

inventory_message = "Laptop available"

try:
    # Main business operation: search for 'Mobile' using index()
    position = inventory_message.index("Mobile")
    print(f"'Mobile' found at position: {position}")

except ValueError as e:
    print(f"Error: {e}")
    print("The requested product 'Mobile' is not listed in the availability message.")

else:
    print("Product search completed successfully.")

finally:
    print("Product search operation completed.")
