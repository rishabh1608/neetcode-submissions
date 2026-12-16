class Solution:
    def trap(self, height: List[int]) -> int:
        n = len(height)
        pre = []
        suf = [0]*n
        m = 0
        for x in height:
            if x > m:
                m = x
            pre.append(m)
        
        m=0
        for i in range(n-1, -1, -1):
            if height[i] > m:
                m = height[i]
            suf[i] = m
        
        water = 0
        for i in range(0, n):
            water += min(pre[i], suf[i]) - height[i]

        return water