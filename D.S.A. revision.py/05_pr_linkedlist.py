#Reverse a singly or doubly linked list
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None

    def append(self, data):
        new_node = Node(data)
        if not self.head:
            self.head = new_node
            return
        last = self.head
        while last.next:
            last = last.next
        last.next = new_node

    def reverse(self):
        prev = None
        current = self.head
        while current:
            next_node = current.next
            current.next = prev
            prev = current
            current = next_node
        self.head = prev

    def print_list(self):
        temp = self.head
        while temp:
            print(temp.data, end="->")
            temp = temp.next
        print("None")

# Example usage:
if __name__ == "__main__":
    ll = LinkedList()
    for i in range(5):
        num = int(input(f"Enter number {i+1}: "))
        ll.append(num)

    print("Original list:")
    ll.print_list()

    ll.reverse()
    print("Reversed list:")
    ll.print_list()
