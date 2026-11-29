
from typing import TypeVar, Generic

# Define a generic type
T = TypeVar("T")


# Create Generic Stack Class
class Stack(Generic[T]):

    def __init__(self):
        self.items: list[T] = []

    # Add an element
    def push(self, item: T) -> None:
        self.items.append(item)

    # Remove and return the top element
    def pop(self) -> T:
        if self.is_empty():
            raise IndexError("Cannot pop from an empty stack")
        return self.items.pop()

    # Return the top element without removing it
    def peek(self) -> T:
        if self.is_empty():
            raise IndexError("Cannot peek an empty stack")
        return self.items[-1]

    # Check if stack is empty
    def is_empty(self) -> bool:
        return len(self.items) == 0

    # Return stack size
    def size(self) -> int:
        return len(self.items)


# Example 1: Stack of integers
int_stack = Stack[int]()

int_stack.push(10)
int_stack.push(20)
int_stack.push(30)

print("Integer Stack:")
print("Top Element:", int_stack.peek())
print("Stack Size:", int_stack.size())
print("Is Empty:", int_stack.is_empty())
print("Popped Element:", int_stack.pop())
print("After Pop:", int_stack.items)


# Example 2: Stack of strings
str_stack = Stack[str]()

str_stack.push("Python")
str_stack.push("Java")
str_stack.push("MySQL")

print("\nString Stack:")
print("Top Element:", str_stack.peek())
print("Stack Size:", str_stack.size())
print("Is Empty:", str_stack.is_empty())
print("Popped Element:", str_stack.pop())
print("After Pop:", str_stack.items)


# Example 3: Test popping from an empty stack
empty_stack = Stack[int]()

print("\nEmpty Stack Test:")

try:
    empty_stack.pop()
except IndexError as error:
    print("Error:", error)


# Example 4: Test peek on an empty stack
try:
    empty_stack.peek()
except IndexError as error:
    print("Error:", error)
