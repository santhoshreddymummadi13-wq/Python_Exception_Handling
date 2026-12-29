# Business Purpose: Iterating through customer records one by one.
# Error Explained: StopIteration occurs when next() is called on an iterator that has no more items left.

customers = iter(["Rahul", "Priya"])

try:
    # Main business operation: call next() three times on a two-item iterator
    print(f"Customer 1: {next(customers)}")
    print(f"Customer 2: {next(customers)}")
    print(f"Customer 3: {next(customers)}")

except StopIteration:
    print("Error: No more customer records available to iterate.")
    print("All customer records in the iterator have already been processed.")

else:
    print("All requested customer records retrieved successfully.")

finally:
    print("Customer record processing operation completed.")
