# Business Purpose: Customer record lookup using a key.
# Error Explained: TypeError occurs when using a mutable (unhashable) type like a list as a dictionary key.

customers = {
    101: "Rahul",
    102: "Priya",
    103: "Amit",
}

invalid_key = [101]

try:
    # Main business operation: attempt to look up a customer using a list key
    customer_name = customers[invalid_key]
    print(f"Customer found: {customer_name}")

except TypeError as e:
    print(f"Error: {e}")
    print("Dictionary keys must be immutable types such as int or str, not a list.")

else:
    print("Customer record lookup completed successfully.")

finally:
    print("Customer record lookup operation completed.")
