class MinStack:
    def __init__(self):
        self.ls = []

    def push(self, val: int) -> None:
        if not self.ls:
            current_min = val
        else:
            current_min = min(val, self.ls[-1][1])
        self.ls.append((val, current_min))

    def pop(self) -> None:
        self.ls.pop()

    def top(self) -> int:
        return self.ls[-1][0]

    def getMin(self) -> int:
        return self.ls[-1][1]
