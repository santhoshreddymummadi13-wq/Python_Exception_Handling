# Business Purpose: Removing an inactive customer from the customer ID set.
# Error Explained: KeyError occurs when set.remove() is called with an item that does not exist in the set.

customer_ids = {101, 102, 103}

try:
    # Main business operation: remove missing customer ID 999
    customer_ids.remove(999)
    print(f"Remaining customer IDs: {customer_ids}")

except KeyError as e:
    print(f"Error: Customer ID {e} not found in the set.")
    print("Use discard() if you want to remove an ID without raising an error when missing.")

else:
    print("Customer ID removed successfully.")

finally:
    print("Customer removal operation completed.")
