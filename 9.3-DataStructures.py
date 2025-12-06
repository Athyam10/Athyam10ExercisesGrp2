#Implement a Queue (First-In, First-Out) using a list, demonstrating the append() and pop(0) methods, 
#and discuss why using a collections.deque is more efficient for this purpose.

from collections import deque
class Queue:
    def __init__(self):
        self.items = []
    
    def enqueue(self, item):
        self.items.append(item)
    
    def dequeue(self):
        if not self.is_empty():
            return self.items.pop(0)
        else:
            raise IndexError("Dequeue from empty queue")
    
    def is_empty(self):
        return len(self.items) == 0
    
    def size(self):
        return len(self.items)
    
# Demonstration of Queue using list
queue = Queue()
queue.enqueue(1)
queue.enqueue(2)
print(queue.dequeue())  # Output: 1
print(queue.dequeue())  # Output: 2

# Explanation:
# Using a list for a queue is straightforward, but the pop(0) operation is inefficient
# because it requires shifting all the other elements in the list, resulting in O(n) time complexity.

