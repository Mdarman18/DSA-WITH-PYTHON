#Given a singly linked list, find the middle node. If there are two middle nodes, return the second one.
class Node:
    def __init__(self,data):
        self.data=data
        self.next=None
def find_middle(head):
    slow = head
    fast = head

    # Move fast by two steps and slow by one step
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next

    return slow
num_1=int(input("Enter the number:"))
num_2=int(input("Enter the number:"))
num_3=int(input("Enter the number:"))
num_4=int(input("Enter the number:"))
num_5=int(input("Enter the number:"))
head=Node(num_1)
node2=Node(num_2)
node3=Node(num_3)
node4=Node(num_4)
node5=Node(num_5)
head.next=node2
node2.next=node3
node3.next=node4
node4.next=node5
node5=None
current= head
middle_node = find_middle(head)
print("Middle node data:", middle_node.data)
