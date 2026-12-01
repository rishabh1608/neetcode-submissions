class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        n = len(nums)
        hashmap = {}
        for x in nums:
            hashmap[x] = x+1
        
        maxC = 0
        startingNums = []

        for x in nums:
            if x-1 not in hashmap:
                startingNums.append(x)
        
        for x in startingNums:
            count = 0
            i = x
            while i in hashmap:
                count +=1
                i+=1

            maxC = max(count, maxC)

        return maxC    

        
            