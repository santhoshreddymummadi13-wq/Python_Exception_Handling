# Business Purpose: Banking interest calculation per customer.
# Error Explained: ZeroDivisionError occurs when dividing a number by zero.

total_interest = 50000
customer_count = 0

try:
    # Main business operation: calculate average interest per customer
    interest_per_customer = total_interest / customer_count
    print(f"Interest per customer: {interest_per_customer}")

except ZeroDivisionError as e:
    print(f"Error: {e}")
    print("Cannot divide total interest by zero customers.")

else:
    print("Interest calculation completed successfully.")

finally:
    print("Banking interest calculation operation completed.")
