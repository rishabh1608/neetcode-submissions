class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        n = len(temperatures)
        stack = []
        result = [0] * n

        for i in range(0, n):
            while len(stack) > 0 and temperatures[i] > temperatures[stack[-1]]:
                prevIndex = stack.pop()
                result[prevIndex] = i - prevIndex
            stack.append(i)

        return result