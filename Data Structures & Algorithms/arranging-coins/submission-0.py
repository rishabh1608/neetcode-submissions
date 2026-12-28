class Solution:
    def arrangeCoins(self, n: int) -> int:
        l = 1
        r = (n+1) // 2

        while l <= r:
            m = (l+r)//2
            s = (m*(m+1)) // 2

            if s == n:
                return m
            
            if s <= n:
                l= m+1
            else:
                r = m-1

        return l-1