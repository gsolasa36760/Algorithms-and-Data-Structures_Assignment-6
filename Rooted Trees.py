"""The implementation defines a tree structure where each node holds a value and references to its children and siblings using a linked list.
Nodes can be added or removed from the tree, and the tree's hierarchy is displayed with indentation to represent parent-child relationships.
The structure supports dynamic management of child nodes and efficient navigation through sibling nodes.
"""


class TreeNode:
    def __init__(self, value):
        # Initializing the node with a value and a linked list for children
        self.value = value
        self.first_child = None
        self.next_sibling = None

    def add_child(self, child_node):
        # Adding a child node to the current node using a linked list structure
        if not self.first_child:
            self.first_child = child_node
        else:
            # Traverse to the last sibling and append the new child as the next sibling
            current = self.first_child
            while current.next_sibling:
                current = current.next_sibling
            current.next_sibling = child_node

    def remove_child(self, child_value):
        # Removing a child node by value (
        current = self.first_child
        prev = None
        while current:
            if current.value == child_value:
                if prev:
                    prev.next_sibling = current.next_sibling
                else:
                    self.first_child = current.next_sibling
                return
            prev = current
            current = current.next_sibling

    def display(self, level=0):
        # Displaying the tree structure with indentation to represent hierarchy
        print(' ' * level * 2 + str(self.value))
        current = self.first_child
        while current:
            current.display(level + 1)
            current = current.next_sibling

# Example usage
root = TreeNode(1)
child1 = TreeNode(2)
child2 = TreeNode(3)
child3 = TreeNode(4)

# Adding children to the root node
root.add_child(child1)  
root.add_child(child2)
root.add_child(child3)

# Adding a child to child1
child1.add_child(TreeNode(5))  
child1.add_child(TreeNode(6))

# Adding a child to child2
child2.add_child(TreeNode(7))  

# Displaying the tree structure with hierarchical view
root.display()
