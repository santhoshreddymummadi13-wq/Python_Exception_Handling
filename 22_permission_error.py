# Business Purpose: Accessing restricted company documents.
# Error Explained: PermissionError occurs when the program lacks sufficient permissions to access a file or resource.

try:
    # Main business operation: simulate denied access to a restricted file
    raise PermissionError("Access denied to company file")

except PermissionError as e:
    print(f"Error: {e}")
    print("Contact your system administrator to request access permissions.")

else:
    print("Company document accessed successfully.")

finally:
    print("Restricted company document operation completed.")
