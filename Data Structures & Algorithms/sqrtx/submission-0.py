class Solution:
    def mySqrt(self, x: int) -> int:
        if x == 0:
            return 0
        if x <= 2:
            return 1
        
        l = 0
        r = x//2
        res = 0

        while l <=r:
            m = l + (r-l)//2
            prod = m*m

            if prod>x:
                r = m-1
            elif prod < x:
                l = m+1
                res = m
            else:
                return m

        return res
            

