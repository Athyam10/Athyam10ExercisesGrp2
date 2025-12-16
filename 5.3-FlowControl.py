#Compute the factorial of a user-input number using a for loop, then rewrite it using a while loop, and compare their syntactic clarity.
def factorial_for_loop(n):
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result
def factorial_while_loop(n):
    result = 1
    i = 1
    while i <= n:
        result *= i
        i += 1
    return result
# Example usage
num = 5
print("Factorial of", num, "using while loop is:", factorial_while_loop(num))
print("Factorial of", num, "using for loop is:", factorial_for_loop(num))
print("Both methods yield the same result:", factorial_for_loop(num) == factorial_while_loop(num))
