# Business Purpose: Performing operating system-level company file operations.
# Error Explained: OSError occurs when a system-related operation such as file handling fails.

try:
    # Main business operation: simulate an operating system file error
    raise OSError("Company file operation failed")

except OSError as e:
    print(f"Error: {e}")
    print("Verify disk space, file paths, and system availability.")

else:
    print("Company file operation completed successfully.")

finally:
    print("Company file operations completed.")
