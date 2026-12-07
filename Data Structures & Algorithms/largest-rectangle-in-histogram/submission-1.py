class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        stack = []
        n = len(heights)
        area = 0

        for i in range(0, n):
            x = heights[i]
            index = i
            while len(stack) > 0 and x < stack[-1][1]:
                [index, val] = stack.pop()
                area = max(area, val * (i-index))
            
            stack.append([index, x])

        for x in stack:
            [index, val] = x
            area = max(area, (n-index)* val)


        return area