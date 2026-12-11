class Solution:
    def validPalindrome(self, s: str) -> bool:
        def isPalin(s1: list) -> bool:
            i = 0
            j = len(s1)-1
            while i<j:
                if s1[i] != s1[j]:
                    return False
                i+=1
                j-=1
            return True
        
        ch = list(s)
        i=0
        j= len(ch)-1

        while i<j:
            if ch[i] != ch[j] and not (isPalin(ch[i+1:j+1]) or isPalin(ch[i:j])):
                return False
            i+=1
            j-=1
        

        return True
