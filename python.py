def find_symmetric_difference(set1, set2):
    result = set1.symmetric_difference(set2)
    return result

print("--- Case A ---")
set_A1 = {'blue', 'green'}
set_A2 = {'blue', 'yellow'}

symmetric_A = find_symmetric_difference(set_A1, set_A2)
print(f"Set 1: {set_A1}")
print(f"Set 2: {set_A2}")
print(f"Symmetric Difference: {symmetric_A}\n")


print("--- Case B ---")
set_B1 = {1, 2, 3, 4, 5}
set_B2 = {1, 5, 6, 7, 8, 9}

symmetric_B = find_symmetric_difference(set_B1, set_B2)
print(f"Set 1: {set_B1}")
print(f"Set 2: {set_B2}")
print(f"Symmetric Difference: {symmetric_B}")