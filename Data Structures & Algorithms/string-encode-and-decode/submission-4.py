class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded_s = ""
        if len(strs) == 0:
            return ""
        for x in strs:
            encoded_s += str(len(x))+","
        encoded_s = encoded_s[:-1]
        encoded_s += "_" + "".join(strs)
        return encoded_s

    def decode(self, s: str) -> List[str]:
        if s == "":
            return []
        lengths_s = s.split("_")[0].split(",")
        lengths = [int(x) for x in lengths_s]
        res = []
        words = s[len(s.split("_")[0])+1 : ]
        i=0
        j=0
        
        while j < len(lengths):
            res.append(words[ i: i + lengths[j] ])
            i+=lengths[j]
            j+=1
        return res
