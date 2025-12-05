#Given a singly linked list, count how many nodes contain even numbers
class Node:
    def __init__(self,data):
        self.data=data
        self.next=None
head=Node(12)
node2=Node(7)
node3=Node(20)
node4=Node(9)
node5=Node(18)
head.next=node2
node2.next=node3
node3.next=node4
node4.next=node5
node5.next=None
current = head
count = 0
while current is not None:
    if current.data % 2 ==0 :
        count += 1
    else:
        pass
    current=current.next
#print(current.data)
print(" The total number of Node thats contain  even number is: ",count)
    