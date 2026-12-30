class Solution:
    def moveZeroes(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        l = 0
        r = 0

        while r < len(nums) and l < len(nums):
            if nums[r] != 0 and nums[l] == 0:
                nums[r], nums[l] = nums[l], nums[r]
                r+=1
                l+=1
            else:
                r+=1
            
            if nums[l] != 0:
                l+=1
            
        