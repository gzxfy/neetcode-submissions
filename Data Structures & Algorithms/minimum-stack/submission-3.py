class MinStack:

    def __init__(self):
        self.stack = []
        self.minStack = []

    def push(self, val: int) -> None:
        if len(self.minStack) == 0:
            self.minStack.append(val)
        elif val <= self.minStack[-1]:
            self.minStack.append(val)
        
        self.stack.append(val)
        

    def pop(self) -> None:
        if len(self.stack) == 0:
            return None

        holder = self.stack.pop()
        
        if holder == self.minStack[-1]:
            self.minStack.pop()

    def top(self) -> int:
        if len(self.stack) == 0:
            return None

        return self.stack[-1]

    def getMin(self) -> int:
        

        return self.minStack[-1]
