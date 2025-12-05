class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
class LinkedList:
    def __init__(self):
        self.head = None
    def insert_at_beginning(self, data):
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node
    def print_list(self):
            temp = self.head
            while temp:
             print(temp.data, end="->")
             temp = temp.next
            print("None")  # Indicates the end of the list
l = LinkedList()
l.insert_at_beginning(3)
l.insert_at_beginning(5)
l.insert_at_beginning(6)
#l.insert_last("S")
#l.insert_last("d")
l.print_list()

