#A linked list =50 <- 60<-30<-50
#add 35 at begning
class Node:
    def __init__(self,value):
        self.data=value
        self.next=None
class LinkList:
    def __init__(self):
        self.head=None
    def append(self,value):
        new_node=Node(value)
        if not self.head:
            self.head=new_node
            return
        curr=self.head
        while curr.next is not None:
            curr=curr.next
        curr.next=new_node
    def print_list(self):             # <-- also inside
        curr = self.head
        while curr:
            print(curr.data, end=" -> ")
            curr = curr.next
        print("None")
l=LinkList()
l.append(35)
l.append(50)
l.append(60)
l.append(30)
l.append(50)
l.print_list()
l.append(35)
print(l)
        