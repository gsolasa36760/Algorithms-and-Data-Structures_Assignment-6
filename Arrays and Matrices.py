"""The implementation defines a class for an array that supports operations such as inserting, deleting, and accessing elements while
handling index validation. It uses a list to store elements and provides a method to display the entire array. Additionally, a matrix class is implemented to represent a 2D grid, allowing values to be set and
retrieved at specific positions, ensuring valid indices, and offering a method to display the matrix in a readable format."""

class Array:
    def __init__(self):
        self.arr = []

    # Inserting an element at the end of the array
    def insert(self, element):
        self.arr.append(element)

    # Deleting an element at a specific index
    def delete(self, index):
        if 0 <= index < len(self.arr):
            self.arr.pop(index)
        else:
            print("Index out of range")

    # Accessing an element at a specific index
    def access(self, index):
        if 0 <= index < len(self.arr):
            return self.arr[index]
        else:
            print("Index out of range")
            return None

    # Displaying the entire array
    def display(self):
        print(self.arr)


# Example usage
array = Array()
array.insert(10)
array.insert(20)
array.insert(30)
array.display()
array.delete(1)
array.display()
print(array.access(1))


class Matrix:
    def __init__(self, rows, cols):
        self.matrix = [[0 for _ in range(cols)] for _ in range(rows)]

    # Setting a value at a specific row and column
    def set_value(self, row, col, value):
        if 0 <= row < len(self.matrix) and 0 <= col < len(self.matrix[0]):
            self.matrix[row][col] = value
        else:
            print("Invalid index")

    # Getting a value from a specific row and column
    def get_value(self, row, col):
        if 0 <= row < len(self.matrix) and 0 <= col < len(self.matrix[0]):
            return self.matrix[row][col]
        else:
            print("Invalid index")
            return None

    # Displaying the matrix
    def display(self):
        for row in self.matrix:
            print(row)


# Example usage
matrix = Matrix(3, 3)
matrix.set_value(0, 1, 5)
matrix.display()
print(matrix.get_value(0, 1))

