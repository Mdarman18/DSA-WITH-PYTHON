#Given a singly linked list, find the maximum value stored in any node of the list.

class Node:
        def __init__(self,data):
            self.data=data
            self.next=None
head=Node(10)
head=Node(12)
node2=Node(7)
node3=Node(25)
node4=Node(9)
node5=Node(18)
head.next=node2
node2.next=node3
node3.next=node4
node4.next=node5
node5.next=None
      
current=head
maximum = current.data  # Start with head's value

while current is not None:
    if current.data > maximum:
        maximum = current.data
    current = current.next

print("Maximum value in the list is:", maximum)

