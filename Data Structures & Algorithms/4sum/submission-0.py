class Solution:
    def fourSum(self, nums: List[int], target: int) -> List[List[int]]:
        nums.sort()
        res = []
        hmap = {}
        n = len(nums)

        for i in range(0, n-1):
            j = i+1
            for j in range(i+1, n-1):
                l = j+1
                r = n-1
                val = target - nums[i] - nums[j]
                while l<r:
                    if nums[l]+ nums[r] == val:
                        key = str(nums[i])+ "_" + str(nums[j])+ "_" + str(nums[l])+ "_" + str(nums[r])
                        hmap[key] = [nums[i], nums[j], nums[l], nums[r]]
                        l+=1
                        r-=1
                    elif nums[l]+ nums[r] > val:
                        r-=1
                    else:
                        l+=1
        for x in hmap.values():
            res.append(x)
        
        return res