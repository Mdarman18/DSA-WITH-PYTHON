class Node:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None

def insert(root, key):
    if root is None:
        return Node(key)
    if key < root.key:
        root.left = insert(root.left, key)
    else:
        root.right = insert(root.right, key)
    return root

def inorder(root):
    return inorder(root.left) + [root.key] + inorder(root.right) if root else []

def preorder(root):
    return [root.key] + preorder(root.left) + preorder(root.right) if root else []

def postorder(root):
    return postorder(root.left) + postorder(root.right) + [root.key] if root else []

# Example usage
root = None
for val in [50, 30, 70, 20, 40, 60, 80]:
    root = insert(root, val)

print("In-order:", inorder(root))
print("Pre-order:", preorder(root))
print("Post-order:", postorder(root))
