'''class Node:
    def __init__(self, value):
        self.data=value
        self.next=None
a=None(1)
print(a)'''
'''class Node:
    def __init__(self, value):
        self.data = value
        self.next = None

a = Node(1)
print(a.data)'''
class Node:
    def __init__(self, value):
        self.data = value
        self.next = None

'''# Create two nodes
node1 = Node(10)
node2 = Node(20)

# Link node1 to node2
node1.next = node2

# Print their data and addresses
print("node1 data:", node1.data)
print("node1 next (address of node2):", node1.next)

print("node2 data:", node2.data)
print("node2 next:", node2.next)'''
class Node:
    def __init__(self, value):
        self.data = value
        self.next = None

node1 = Node(10)

# Check if node1.next is None
if node1.next is None:
    print("node1.next is None (empty pointer)")
else:
    print("node1.next is not None")
