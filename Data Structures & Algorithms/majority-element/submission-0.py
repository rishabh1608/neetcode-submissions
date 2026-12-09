class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        count = 1
        res = nums[0]

        for x in nums:
            if count == 0:
                res = x
                count+=1
            elif x == res:
                count+=1
            else:
                count-=1
            
        return res