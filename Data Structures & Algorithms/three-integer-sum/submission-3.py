class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        res = []
        hashmap = {}
        n = len(nums)
        for i in range(0, n-2):
            val = -1*nums[i]
            j = i+1
            k = n-1
            while j < k:
                sums = nums[j] + nums[k]
                if sums == val:
                    key = str(nums[i]) +"-"+ str(nums[j]) +"-" + str(nums[k])
                    hashmap[key] = [nums[i], nums[j], nums[k]]
                    j+=1
                    k-=1
                elif sums < val:
                    j+=1
                else:
                    k-=1

        for x in hashmap.values():
            res.append(x)

        return res
