class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        res = []
        hashMap = {}

        for x in nums:
            hashMap[x] = hashMap.get(x, 0) + 1

        freq = [[] for _ in range(len(nums)+1)]
        
        for val, count in hashMap.items():
            freq[count].append(val)
        i = len(nums)
        while i > 0 and k > 0:
            if len(freq[i]) > 0:
                arr = freq[i]
                res += arr[: min(k, len(arr))]
                k-= len(arr)
            i-=1
            
        
        return res 