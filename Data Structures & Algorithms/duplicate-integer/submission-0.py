class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        hashMap = {}
        for x in nums:
            if x in hashMap: 
                return True
            hashMap[x] = True
        return False