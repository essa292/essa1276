def symmetric_difference(set_a, set_b):
    result = set_a.symmetric_difference(set_b)
    return sorted(result)

# Example sets
A = {1, 2, 3, 4, 5}
B = {4, 5, 6, 7, 8}

# Get and print result
output = symmetric_difference(A, B)
print("Symmetric Difference:", output)
