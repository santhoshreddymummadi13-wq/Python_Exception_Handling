# Business Purpose: Calculating employee bonus inside a payroll function.
# Error Explained: UnboundLocalError occurs when a local variable is referenced before it is assigned inside a function.

def calculate_bonus():
    print(f"Initial bonus value: {bonus}")
    bonus = 5000
    return bonus


try:
    # Main business operation: run the bonus calculation function
    result = calculate_bonus()
    print(f"Calculated bonus: {result}")

except UnboundLocalError as e:
    print(f"Error: {e}")
    print("Assign a value to the local variable 'bonus' before printing or using it.")

else:
    print("Employee bonus calculation completed successfully.")

finally:
    print("Employee bonus calculation operation completed.")
