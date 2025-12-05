class Stack:
    def __init__(self):
        self.values=[]
    def push(self,x):
        self.values=[x]+self.values
    def pop(self):
        return self.values.pop(0)
    def peep(self, i):
        # returns the i-th element from top (i = 1 means top)
        if i <= 0 or i > len(self.values):
            return None  # or raise IndexError
        return self.values[i-1]
    def change(self, i, new_val):
        if i <= 0 or i > len(self.values):
         raise IndexError("Stack index out of range")
        self.values[-i] = new_val
s=Stack()
s.push(10)
s.push(40)
s.push(20)
s.push(30)
print(s.peep(1))     # first from top
print(s.peep(2))     # second from top
print(s.peep(3)) 
#print(s.change(3,4))
# third from top
#s.pop()
print(s.values)#Note:- push nd pop always top of node