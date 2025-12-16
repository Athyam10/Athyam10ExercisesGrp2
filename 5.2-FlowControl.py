#Use a for loop with the range() function and an if statement to print all even numbers between 1 and 50, then rewrite it using a single while loop.

def print_even_numbers_for_loop():
    print("Even numbers between 1 and 50 using for loop:")
    for num in range(1, 51):
        if num % 2 == 0:
            print(num, end=' ')
    print()  # for newline

def print_even_numbers_while_loop():
    print("Even numbers between 1 and 50 using while loop:")
    num = 2
    while num <= 50:
        print(num, end=' ')
        num += 2
    print()  # for newline

print_even_numbers_for_loop()
print_even_numbers_while_loop()