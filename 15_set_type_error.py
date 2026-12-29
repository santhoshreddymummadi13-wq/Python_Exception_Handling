# Business Purpose: Maintaining a collection of unique customer IDs.
# Error Explained: TypeError occurs when adding an unhashable (mutable) object like a list to a set.

customer_ids = {101, 102, 103}
new_ids_list = [104, 105]

try:
    # Main business operation: try adding a list directly to the set
    customer_ids.add(new_ids_list)
    print(f"Updated customer IDs: {customer_ids}")

except TypeError as e:
    print(f"Error: {e}")
    print("Cannot add a list to a set. Use update() to add multiple items.")

else:
    print("Customer ID set updated successfully.")

finally:
    print("Unique customer IDs operation completed.")
