class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
        hMap = {}
        n = len(nums)
        i = 0
        j = 1
        if k == 0:
            return False

        hMap[nums[i]] = True
        while j < n:
            if nums[j] in hMap:
                return True
            else:
                hMap[nums[j]] = True
            
            if j-i == k:
                hMap.pop(nums[i])
                i+=1
            j+=1

            
        return False