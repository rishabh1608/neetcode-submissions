class MinStack:

    def __init__(self):
        self.st = []
        self.minSt = []

    def push(self, val: int) -> None:
        self.st.append(val)
        val = min(val, self.minSt[-1] if self.minSt else val)
        self.minSt.append(val)

    def pop(self) -> None:
        self.st.pop()
        self.minSt.pop()

    def top(self) -> int:
        val = self.st[-1]
        return val

    def getMin(self) -> int:
        return self.minSt[-1]
