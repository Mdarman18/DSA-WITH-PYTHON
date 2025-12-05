class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
        self.prev = None

def insert_after_node(node, data):
    if node is None:
        print("Error: Given node is None")
        return
    new_node = Node(data)
    new_node.prev = node
    new_node.next = node.next
    if node.next:
        node.next.prev = new_node
    node.next = new_node

def display(head):
    curr = head
    while curr:
        print(curr.data, end=" <-> ")
        curr = curr.next
    print("None")
head = Node(1)
current = head
for i in range(2, 7): 
    new_node = Node(i)
    current.next = new_node
    new_node.prev = current
    current = new_node

print("Original list:")
display(head)
third_node = head.next.next
insert_after_node(third_node, 99)

print("\nList after inserting 99 after node 3:")
display(head)
