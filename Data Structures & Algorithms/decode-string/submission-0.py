class Solution:
    def decodeString(self, s: str) -> str:
        stack = []
        res = ""
        for x in s:
            if x.isdigit():
                val = int(x)
                if stack and stack[-1].isnumeric():
                    val = val + (int(stack.pop())*10)
                stack.append(str(val))
            elif x == "]":
                temp = ""
                while stack and stack[-1] != "[":
                    temp = stack.pop() + temp
                
                stack.pop() # remove "["
                count = int(stack.pop())
                temp = temp * count
                stack.append(temp)
            else:
                stack.append(x)
        
        while stack:
            res = stack.pop() + res
        
        return res