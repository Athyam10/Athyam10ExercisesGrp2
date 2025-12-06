#Write a function that takes a list, appends an item to it, and does not return anything. 
#Call the function using a global list and explain why the global list was permanently modified.

# Define a global list
global_list = [10, 20, 30]

def append_to_list(lst, item):
    lst.append(item)

# Call the function to append an item
append_to_list(global_list, 40)

# Print the global list to show it has been modified
print("Global list after appending:", global_list)  # Output: Global list after appending: [10, 20, 30, 40]

# Explanation:
# The global list was permanently modified because lists in Python are mutable objects.
# When we pass the global list to the function, we are passing a reference to the same list object in memory.
# Therefore, any modifications made to the list inside the function affect the original list.
