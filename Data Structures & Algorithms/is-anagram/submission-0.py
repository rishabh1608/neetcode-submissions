class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        hashMap = {}
        for x in s:
            hashMap[x] = hashMap.get(x, 0) + 1
        
        for x in t:
            hashMap[x] = hashMap.get(x, 0) - 1
            if hashMap.get(x, 0) == 0:
                hashMap.pop(x, None)
        
        return not hashMap
