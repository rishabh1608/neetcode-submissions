class Solution:
    def maxArea(self, heights: List[int]) -> int:
        n = len(heights)
        i = 0
        j = n-1
        area = 0
        while i<j:
            a = min(heights[i], heights[j])*(j-i)
            area = max(area, a)
            if heights[i] < heights[j]:
                i+=1
            else:
                j-=1
        
        return area