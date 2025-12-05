class Node:
    def __init__(self, value):
        self.data = value
        self.next = None
class LinkedList:
    def __init__(self):
        self.head = None
    def Insertion_at_begining(self,vaules):
        new_node = Node(vaules)
        new_node.next = self.head  # Link the new node to the existing list
        self.head = new_node
    def Insertion_at_end(self,values):
        new_node=Node(values)
        curr=self.head
        while curr.next.next is not None:
            curr = curr.next
        curr.next = new_node
    def reverse(self):
        prev = None
        current = self.head
        while current is not None:
            next_node = current.next
            current.next = prev
            prev = current
            current = next_node
        self.head = prev  # Important!
        return prev
    def print_list(self):             # <-- also inside
        curr = self.head
        while curr:
            print(curr.data, end=" -> ")
            curr = curr.next
        print("None")
l=LinkedList()
l.Insertion_at_begining(54)
l.Insertion_at_begining(60)
l.Insertion_at_begining(87)
l.Insertion_at_begining(4)
l.print_list()
l.reverse()
l.print_list()

        