class MinStack:
    def __init__(self):
        self.stack=[]
    def push(self,val=None):
        if not self.stack:
            self.stack.append((val,val))
        self.stack.append((val,min(self.stack[-1][1],val)))
    def pop(self):
        self.stack.pop()
    def top(self):
        return self.stack[-1][0]
    def min(self):
        return self.stack[-1][-1]
