# Business Purpose: Financial compound growth calculation.
# Error Explained: OverflowError occurs when a numeric result is too large to be represented in Python.

import math

try:
    # Main business operation: compute exponential financial growth factor
    growth_factor = math.exp(1000)
    print(f"Calculated growth factor: {growth_factor}")

except OverflowError as e:
    print(f"Error: {e}")
    print("The financial calculation result exceeded the maximum representable number.")

else:
    print("Financial calculation completed successfully.")

finally:
    print("Financial calculation operation completed.")
