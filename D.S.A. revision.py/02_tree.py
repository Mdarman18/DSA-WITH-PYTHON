class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None

# Build the tree
root = Node(10)
root.left = Node(20)
root.right = Node(30)
root.left.left = Node(40)
root.left.right = Node(50)
root.right.right = Node(60)

# Height of tree
def height(node):
    if node is None:
        return 0
    return 1 + max(height(node.left), height(node.right))

# Count total nodes
def count_nodes(node):
    if node is None:
        return 0
    return 1 + count_nodes(node.left) + count_nodes(node.right)

# Count leaf nodes
def count_leaves(node):
    if node is None:
        return 0
    if node.left is None and node.right is None:
        return 1
    return count_leaves(node.left) + count_leaves(node.right)

print("Height of tree:", height(root))
print("Total nodes:", count_nodes(root))
print("Leaf nodes:", count_leaves(root))
