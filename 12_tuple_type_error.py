# Business Purpose: Order management where order details are stored in a tuple.
# Error Explained: TypeError occurs when attempting to modify an element of an immutable tuple.

order = ("ORD101", "Laptop", 55000)

try:
    # Main business operation: try modifying the first element of the order tuple
    order[0] = "ORD999"
    print(f"Updated order: {order}")

except TypeError as e:
    print(f"Error: {e}")
    print("Order tuples cannot be modified directly because tuples are immutable.")

else:
    print("Order update completed successfully.")

finally:
    print("Order management operation completed.")
