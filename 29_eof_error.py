# Business Purpose: Reading customer input from an input stream.
# Error Explained: EOFError occurs when an input operation hits the end of the input stream without receiving data.

try:
    # Main business operation: simulate an unexpected end of customer input stream
    raise EOFError("Input stream ended unexpectedly")

except EOFError as e:
    print(f"Error: {e}")
    print("Customer input was interrupted before completing entry.")

else:
    print("Customer input received successfully.")

finally:
    print("Customer input processing operation completed.")
