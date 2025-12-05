#Question:- average of linkedlist
class Node:
    def __init__(self,value):
        self.next=None
        self.data=value
node1=Node(100)
node2=Node(20)
node3=Node(400)
node4=Node(30)
node1.next=node2
node2.next=node3
node3.next=node4
node4.next=None
current=node1
count=0
sum=0
while current is not None:
    sum += current.data
    count+= 1
    print(current.data)     # Print each node's value
    print(current)          # Print node address
    print(sum)              # Print running sum
    current = current.next
print(current)
print("The sum is :",sum)
print("the number of node is :",count)
average=sum // count
print(f"The average is :{average}")