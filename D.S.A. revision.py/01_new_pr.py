class Node:
    def __init__(self, value):
        self.data = value
        self.next = None
class LinkedList:
    def __init__(self):
        self.head = None

    def append(self, value):           # <-- indented inside LinkedList
        new_node = Node(value)
        if not self.head:
            self.head = new_node
            return
        curr = self.head
        while curr.next is not None:
            curr = curr.next
        curr.next = new_node

    def print_list(self):             # <-- also inside
        curr = self.head
        while curr:
            print(curr.data, end=" -> ")
            curr = curr.next
        print("None")
    
    def reverse(self, head, k):
        prev = None
        current = head
        count = 0
        # Reverse k nodes
        while current and count < k:
            nxt = current.next
            current.next = prev
            prev = current
            current = nxt
            count += 1
            
        if next is not None:
           head.next = self.reverse(current, k)
        return prev
    '''def reverse(self, k):
        self.head = self.reverse_k_group(self.head, k)'''
        

# Usage
L= LinkedList()
L.append(20)
L.append(400)
L.append(30)
L.append(100)
L.print_list()
#L.append(80)
L.reverse(2)
L.print_list()