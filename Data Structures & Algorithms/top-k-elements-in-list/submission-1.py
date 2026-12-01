class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        res = []
        hashMap = {}

        for x in nums:
            hashMap[x] = hashMap.get(x, 0) + 1

        arr = []
        for val, count in hashMap.items():
            arr.append([count, val])
        
        arr.sort()
        while len(res)< k:
            res.append(arr.pop()[1])
        
        return res 