class Node:
    def __init__(self,data):
            self.data=data
            self.next=None
head=Node(10)
node2=Node(20)
node3=Node(40)
node4=Node(70)
head.next=node2
node2.next=node3
node3.next=node4
node4.next=node2
#
current = head
while current.next.next is not None:
    current = current.next
current.next = None

# Print the updated list
current = head
while current is not None:
    print(current.data, end=" ")
    current = current.next
    def detectLoop(self, head):
        self.head=head
        #code here
        slow=head
        fast=head
        while(fast and fast.next):
            slow=slow.next
            fast=fast.next.next
            if slow == fast:
                return True
        return False
current = head
while current is not None:
    print(current.data, end=" ")
    current = current.next
    



