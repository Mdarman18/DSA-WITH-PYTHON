class Node:
    def __init__(self,data):
        self.data=data
        self.next=None
class LinkedList:
    def __init__(self):
        self.head=None
    def insert_at_beginning(self, data):
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node

    def insert_after(self, node, data):
        if node is None:
            print("The given node is not in the LinkedList.")
            return
        new_node = Node(data)
        new_node.next = node.next
        node.next = new_node

    def insert_last(self, data):
        new_node = Node(data)
        if self.head is None:
            self.head = new_node
            return
        temp = self.head
        while temp.next:
            temp = temp.next
        temp.next = new_node
            
    def Delete_from_begning(self):
        if self.head is None:
            print("No node is here")
            return
        self.head=self.head.next
    def print_list(self):
        temp = self.head
        while temp:
            print(temp.data, end="->")
            temp = temp.next
        print("None")  # Indicates the end of the list
# Example usage:
l = LinkedList()
l.insert_at_beginning(3)
l.insert_at_beginning(5)
l.insert_at_beginning(6)
l.insert_after(l.head.next,8)
l.insert_after(l.head.next.next,8)
l.Delete_from_begning()
l.insert_last("S")
l.insert_last("d")
l.print_list()
   
