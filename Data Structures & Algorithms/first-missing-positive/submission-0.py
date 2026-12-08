class Solution:
    def firstMissingPositive(self, nums: List[int]) -> int:
        val = 1
        hashMap = {}
        for x in nums:
            hashMap[x] = True

        while val in hashMap:
            val+=1
        
        return val