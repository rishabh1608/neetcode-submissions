class Solution:
    def isPalindrome(self, s: str) -> bool:
        i=0
        trimmed = "".join(c for c in s if c.isalnum()).lower()
        j=len(trimmed)-1
        while i < j:
            if trimmed[i] != trimmed[j]:
                return False
            i+=1
            j-=1
        return True
