class Solution:
    def calPoints(self, operations: List[str]) -> int:
        stack = []

        for x in operations:
            if x == "+" and len(stack) >=2:
                a = stack[-1]
                b = stack[-2]
                stack.append(a+b)
            elif x == "C" and stack:
                stack.pop()
            elif x == "D" and stack:
                a = stack[-1]
                stack.append(2*a)
            else:
                stack.append(int(x))
        
        sum = 0
        for x in stack:
            sum+=x
        return sum

