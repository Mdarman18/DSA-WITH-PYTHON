'''class Node:
    def __init__(self, value):
        self.data=value
        self.next=next
        
node1=Node(90)
node2=Node(100)
node3=Node(180)
node1.next=node2
node2.next=node3
node3.next=None
print(node1.data)
print(node1.next)
print(node2.data)
print(node2.next)
print(node3.data)
print(node3.next)'''
class Node:
    def __init__(self, value):
        self.data = value
        self.next = None

node1 =Node(None)
print(node1.data)