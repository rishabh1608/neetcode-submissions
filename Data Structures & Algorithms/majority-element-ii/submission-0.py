class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        hashMap = {}
        result = set()
        n = len(nums)

        for x in nums:
            hashMap[x] = hashMap.get(x, 0) + 1
            if hashMap[x] > n/3:
                result.add(x)
            if len(result) == 2:
                return list(result)
        
        return list(result)