class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None

root = Node(10)
root.left = Node(20)
root.right = Node(30)
root.right.right = Node(80) # Correct way
root.left.left=Node(50)

def print_tree(node):
    if node is not None:
        print(node.data, end=" ")
        print_tree(node.left)
        print_tree(node.right)

print_tree(root)

