# Business Purpose: Customer management record lookup by ID.
# Error Explained: KeyError occurs when trying to access a dictionary key that does not exist.

customers = {
    101: "Rahul",
    102: "Priya",
    103: "Amit",
}

try:
    # Main business operation: retrieve customer details for ID 105
    customer_name = customers[105]
    print(f"Customer found: {customer_name}")

except KeyError as e:
    print(f"Error: Customer ID {e} not found.")
    print("Please check the customer ID and try again.")

else:
    print("Customer lookup completed successfully.")

finally:
    print("Customer management operation completed.")
