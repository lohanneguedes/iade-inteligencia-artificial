#Implementa um stack em python usando um lista

class Stack:
    def __init__(self):
        self._dados = []

    def push(self, item):
        self._dados.append(item)

    def pop(self):
        return self._dados()
    
    def peek(self):
        return self._dados[-1]