#Initialize a list a = [1, 2] and set b = a. Modify b[0] = 99. Print both a and b to show the reference effect (both changed). 
#Then, start over, use a = b.copy(), modify b, and show that a is now independent.

# Initialize list a
a = [1, 2]
# Set b to reference a
b = a

# Modify b
b[0] = 99
# Print both a and b to show the reference effect
print("After modifying b:")
print("a:", a)  # Output: a: [99, 2]
print("b:", b)  # Output: b: [99, 2]

# Start over
a = [1, 2]
# Use a = b.copy() to create an independent copy
b = a.copy()
# Modify b
b[0] = 99

# Print both a and b to show independence
print("\nAfter copying and modifying b:")
print("a:", a)  # Output: a: [1, 2]
print("b:", b)  # Output: b: [99, 2]