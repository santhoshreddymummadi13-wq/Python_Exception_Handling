# Business Purpose: Customer data processing to standardize text formatting.
# Error Explained: AttributeError occurs when calling a method or attribute that does not exist on the object type.

customer_data = {
    "id": 101,
    "name": "Rahul",
}

try:
    # Main business operation: mistakenly call a string method upper() on a dictionary
    formatted_data = customer_data.upper()
    print(f"Formatted customer data: {formatted_data}")

except AttributeError as e:
    print(f"Error: {e}")
    print("A dictionary does not support the upper() method. Apply it to string values instead.")

else:
    print("Customer data formatting completed successfully.")

finally:
    print("Customer data processing operation completed.")
