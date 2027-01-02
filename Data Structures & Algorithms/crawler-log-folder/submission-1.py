class Solution:
    def minOperations(self, logs: List[str]) -> int:
        stack = []
        
        for x in logs:
            if x == "../":
                if stack:
                    stack.pop()
            elif x != "./":
                stack.append(x)
        
        return len(stack)