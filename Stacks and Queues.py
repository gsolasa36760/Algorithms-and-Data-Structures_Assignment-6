"""The stack class provides basic stack operations such as pushing, popping, and peeking elements, along with checking if the stack is empty.
It uses a list to store the elements and includes a method to display the current stack. The queue class offers functionality to enqueue, dequeue, and peek at elements,
ensuring that the first-in element is processed first, and it also checks if the queue is empty while displaying its contents."""

class Stack:
    def __init__(self):
        self.stack = []

    # Pushing an element onto the stack
    def push(self, element):
        self.stack.append(element)

    # Popping an element from the stack
    def pop(self):
        if self.is_empty():
            print("Stack is empty")
        else:
            return self.stack.pop()

    # Peeking the top element of the stack
    def peek(self):
        if self.is_empty():
            print("Stack is empty")
        else:
            return self.stack[-1]

    # Checking if the stack is empty
    def is_empty(self):
        return len(self.stack) == 0

    # Displaying the stack
    def display(self):
        print(self.stack)


# Example usage
stack = Stack()
stack.push(10)
stack.push(20)
stack.push(30)
stack.display()
print(stack.pop())
stack.display()
print(stack.peek())


class Queue:
    def __init__(self):
        self.queue = []

    # Enqueuing an element to the queue
    def enqueue(self, element):
        self.queue.append(element)

    # Dequeuing an element from the queue
    def dequeue(self):
        if self.is_empty():
            print("Queue is empty")
        else:
            return self.queue.pop(0)

    # Peeking the front element of the queue
    def peek(self):
        if self.is_empty():
            print("Queue is empty")
        else:
            return self.queue[0]

    # Checking if the queue is empty
    def is_empty(self):
        return len(self.queue) == 0

    # Displaying the queue
    def display(self):
        print(self.queue)


# Example usage
queue = Queue()
queue.enqueue(10)
queue.enqueue(20)
queue.enqueue(30)
queue.display()
print(queue.dequeue())
queue.display()
print(queue.peek())

