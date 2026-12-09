class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        n = len(nums)
        count = n
        if n== 0:
            return 0
        j= n-1

        for i in range(n-1, -1, -1):
            if nums[i] == val:
                nums[i], nums[j] = nums[j], nums[i]
                count-=1
                j-=1
            
        return count