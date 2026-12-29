# Business Purpose: Traversing an employee reporting hierarchy.
# Error Explained: RecursionError occurs when a function calls itself endlessly and exceeds Python's recursion limit.

def process_hierarchy(employee):
    # Missing stopping condition (base case) causes infinite recursion
    return process_hierarchy(employee)


try:
    # Main business operation: start processing the employee hierarchy
    process_hierarchy("Manager")

except RecursionError as e:
    print(f"Error: {e}")
    print("Add a stopping condition (base case) to prevent infinite recursion.")

else:
    print("Employee hierarchy processing completed successfully.")

finally:
    print("Employee hierarchy processing operation completed.")
