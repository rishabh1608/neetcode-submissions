class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        r = max(piles)
        l = 1
        res = r
        if h == len(piles):
            return res

        while l<=r:
            k = (r+l) // 2
            count = 0
            for x in piles:
                count += math.ceil(x/k)

            if count <= h:
                res = k
                r = k-1
            else:
                l = k+1
        
        return res
            
