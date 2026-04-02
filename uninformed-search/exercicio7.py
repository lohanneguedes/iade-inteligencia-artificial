#Implementa um stack em python usando uma dequ

from collections import deque

class Stack:
    def __init__(self):
        self.item = deque()

    def push(self, item):
        self.item.append(item)

    def pop(self):
        return self.item.pop()
    
    def peek(self):
        return self.item[-1] 
