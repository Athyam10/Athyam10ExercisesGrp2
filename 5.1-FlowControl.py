#Write a program that finds the largest of three numbers using only nested if statements, 
#then simplify it using and and or logical operators.

def largest_of_three_nested_if(a, b, c):
    if a >= b:
        if a >= c:
            return a
        else:
            return c
    else:
        if b >= c:
            return b
        else:
            return c
        
def largest_of_three_logical_operators(a, b, c):
    if a >= b and a >= c:
        return a
    elif b >= a and b >= c:
        return b
    else:
        return c
    
# Example usage
num1 = 10
num2 = 25
num3 = 15
print("Using nested if statements, the largest number is:", largest_of_three_nested_if(num1, num2, num3))
print("Using logical operators, the largest number is:", largest_of_three_logical_operators(num1, num2, num3))

