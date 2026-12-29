# Business Purpose: Customer name processing to retrieve a specific character.
# Error Explained: IndexError occurs when accessing a character index beyond the string's length.

name = "Rahul"

try:
    # Main business operation: access character at index 10 in customer name
    character = name[10]
    print(f"Character at index 10: {character}")

except IndexError as e:
    print(f"Error: {e}")
    print(f"Customer name '{name}' only has indices 0 to {len(name) - 1}.")

else:
    print("Customer name character lookup completed successfully.")

finally:
    print("Customer name processing operation completed.")
