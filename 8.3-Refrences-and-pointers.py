#Demonstrate why 1000 is 1000 might return False but 5 is 5 returns True (due to Python's optimization for small, frequently used integers).

# Comparing large integers
a = 1000
b = 1000
print(id(a) is id(b))  # This might return False

# Comparing small integers
x = 5
y = 5
print( id(x) is id(y))  # This will return True  

# Explanation:
# Python caches small integers (typically between -5 and 256) for performance reasons.
# Therefore, when you create small integers, they reference the same memory location.
# However, larger integers are not cached in the same way, so they may reference different memory locations even if they have the same value.
