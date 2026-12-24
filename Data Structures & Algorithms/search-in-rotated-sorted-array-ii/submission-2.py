class Solution:
    def search(self, nums: List[int], target: int) -> bool:
        r = len(nums)-1
        l = 0

        while l <= r:
            m = (l+r) // 2

            if target == nums[m]:
                return True
            
            while l<r and nums[l] == nums[m] and nums[m] == nums[r]:
                l+=1
                r-=1

            if nums[l] <= nums[m]:
                if target >= nums[l] and target <= nums[m]:
                    r=m-1
                else:
                    l=m+1
            else:
                if target <= nums[r] and target >= nums[m]:
                    l=m+1
                else:
                    r=m-1

        
        return False