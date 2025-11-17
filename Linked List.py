"""The implementation defines a singly linked list where each node contains data and a reference to the next node.
It allows inserting elements at the end of the list, deleting nodes by value, and traversing the list to display its elements.
The list structure supports dynamic insertion and deletion, ensuring efficient management of elements in a linked sequence."""

class Node:
    def __init__(self, data=None):
        self.data = data
        self.next = None


class SinglyLinkedList:
    def __init__(self):
        self.head = None

    # Inserting an element at the end of the list
    def insert(self, data):
        new_node = Node(data)
        if not self.head:
            self.head = new_node
        else:
            current = self.head
            while current.next:
                current = current.next
            current.next = new_node

    # Deleting a node by value
    def delete(self, data):
        if not self.head:
            print("List is empty")
            return
        if self.head.data == data:
            self.head = self.head.next
            return
        current = self.head
        while current.next:
            if current.next.data == data:
                current.next = current.next.next
                return
            current = current.next
        print("Node with data", data, "not found")

    # Traversing the list and displaying its elements
    def traverse(self):
        current = self.head
        while current:
            print(current.data, end=" -> ")
            current = current.next
        print("None")


# Example usage
linked_list = SinglyLinkedList()
linked_list.insert(10)
linked_list.insert(20)
linked_list.insert(30)
linked_list.traverse()
linked_list.delete(20)
linked_list.traverse()
