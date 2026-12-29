# Business Purpose: Product inventory lookup by position.
# Error Explained: IndexError occurs when trying to access a list index that is out of range.

products = ["Laptop", "Mobile", "Tablet"]

try:
    # Main business operation: access product at index 5
    selected_product = products[5]
    print(f"Selected product: {selected_product}")

except IndexError as e:
    print(f"Error: {e}")
    print(f"Valid index range is 0 to {len(products) - 1}.")

else:
    print("Product inventory lookup completed successfully.")

finally:
    print("Product inventory operation completed.")
