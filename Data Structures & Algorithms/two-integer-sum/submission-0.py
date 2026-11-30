class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hashMap = {}
        for i, x in enumerate(nums):
            if (target-x) in hashMap:
                return [hashMap.get(target-x), i]
            hashMap[x] = i
        
        return []