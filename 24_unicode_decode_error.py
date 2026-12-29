# Business Purpose: Reading an international customer report encoded in raw bytes.
# Error Explained: UnicodeDecodeError occurs when bytes cannot be decoded using the specified character encoding.

raw_data = b"\xff"

try:
    # Main business operation: decode non-ASCII byte data using ASCII encoding
    decoded_text = raw_data.decode("ascii")
    print(f"Decoded customer report: {decoded_text}")

except UnicodeDecodeError as e:
    print(f"Error: {e}")
    print("The report contains bytes that are invalid for ASCII encoding.")

else:
    print("International customer report decoded successfully.")

finally:
    print("International customer report operation completed.")
