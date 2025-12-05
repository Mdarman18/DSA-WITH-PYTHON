class Node:
    def __init__(self,data):
            self.data=data
            self.next=None
num_1=int(input("Enter the number:"))
num_2=int(input("Enter the number:"))
num_3=int(input("Enter the number:"))
num_4=int(input("Enter the number:"))
head=Node(num_1)
node2=Node(num_2)
node3=Node(num_3)
node4=Node(num_4)
head.next=node2
node2.next=node3
node3.next=node4
node4.next=None
x=int(input("Enter the number x :"))
current=head
count=0
while current is not None:
    if current.data == x:
        count+=1
    current=current.next
print("The total number of x thats appear's in the linked list is:",count)