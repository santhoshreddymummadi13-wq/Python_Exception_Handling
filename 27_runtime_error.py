# Business Purpose: Handling an online customer payment transaction.
# Error Explained: RuntimeError is raised when an error occurs during execution that does not fit a more specific exception.

payment_status = "FAILED"

try:
    # Main business operation: verify payment status before completing order
    if payment_status == "FAILED":
        raise RuntimeError("Payment transaction failed. Order could not be processed.")
    print("Payment accepted. Order confirmed.")

except RuntimeError as e:
    print(f"Error: {e}")
    print("Please retry payment or use a different payment method.")

else:
    print("Payment processing completed successfully.")

finally:
    print("Payment processing operation completed.")
