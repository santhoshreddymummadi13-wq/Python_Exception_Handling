# Business Purpose: Product inventory update to add a new item.
# Error Explained: TypeError occurs when using square brackets [] on a method object instead of calling it with ().

products = ["Laptop", "Mobile"]

try:
    # Main business operation: mistakenly use brackets instead of parentheses for append()
    products.append["Tablet"]
    print(f"Updated products: {products}")

except TypeError as e:
    print(f"Error: {e}")
    print("Use parentheses products.append('Tablet') to call the method.")

else:
    print("Product inventory update completed successfully.")

finally:
    print("Product inventory update operation completed.")
