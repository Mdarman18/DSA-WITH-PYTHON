#linked list =10 → 20 → 30 → 40 → None
'''class Node:
    def __init__(self, value):
        self.data = value
        self.next = None

# Create and link nodes
node1 = Node(10)
node2 = Node(20)
node3 = Node(30)
node4 = Node(40)

node1.next = node2
node2.next = node3
node3.next = node4

# Use for loop with iterable logic
current = node1
while current:
    print(current.data)
    current = current.next'''
class Node:
    def __init__(self, value):
        self.data = value
        self.next = None

# Create and link nodes
node1 = Node(10)
node2 = Node(20)
node3 = Node(30)
node4 = Node(40)

node1.next = node2
node2.next = node3
node3.next = node4
# Use for loop with iterable logic
current = node1
count=0
while current is not None:
    count +=1
    print("Data:", current.data)
    print("Address of current node:", current)
    current = current.next
    print("End of list:", current) 
    print(count)

