class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        hashMap = {}
        for x in strs:
            countList = [0] * 26
            for ch in x:
                index = ord(ch.lower()) - 97
                countList[index] = countList[index] + 1
            key = "_".join(map(str, countList))
            hashMap.setdefault(key, []).append(x)
        return list(hashMap.values())
