class Solution:
    def shipWithinDays(self, weights: List[int], days: int) -> int:
        l = 0
        r = 0

        for x in weights:
            r += x
            l = max(l, x)
        
        while l <= r:
            m = (l+r) // 2
            s = 0
            c = 0
            for x in weights:
                s += x
                if s > m:
                    c += 1
                    s = x
            
            if c < days:
                r = m-1
            else:
                l = m+1
        
        return l
                
                    