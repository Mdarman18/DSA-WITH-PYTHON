class Node:
    def __init__(self, value):
        self.data = value
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None
        self.tail = None

    def append(self, value):
        new_node = Node(value)
        if not self.head:
            self.head = new_node
            self.tail = new_node
            return
        self.tail.next = new_node
        self.tail = new_node

    def print_list(self):
        curr = self.head
        while curr:
            print(curr.data, end=" -> ")
            curr = curr.next
        print("None")
L = LinkedList()
L.append(20)
L.append(400)
L.append(30)
L.append(100)
L.print_list()  # Output: 20 -> 400 -> 30 -> 100 -> None
L.append(80)
L.print_list()  # Output: 20 -> 400 -> 30 -> 100 -> 80 -> None
print(f"Starting of linkedlist:{L.head.data}\nLast element of the linkedlist:{L.tail.data}")  # Output: 20 80

     
