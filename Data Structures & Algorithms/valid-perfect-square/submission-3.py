class Solution:
    def isPerfectSquare(self, num: int) -> bool:
        l = 1
        r = num/2

        if num == 1:
            return True
        while l <= r:
            m = (r+l) // 2
            prod = m*m
            if prod == num:
                return True
            
            if prod < num:
                l=m+1
            else:
                r=m-1

        return False