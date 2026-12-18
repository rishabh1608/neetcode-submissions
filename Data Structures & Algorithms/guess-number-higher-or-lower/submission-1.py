# The guess API is already defined for you.
# @param num, your guess
# @return -1 if num is higher than the picked number
#          1 if num is lower than the picked number
#          otherwise return 0
# def guess(num: int) -> int:

class Solution:
    def guessNumber(self, n: int) -> int:
        r = n
        l = 0
        m = (r-l)//2
        if guess(n) == 0:
            return n
        res = guess(m)
        while res != 0:
            m = l + ((r-l)//2)
            res = guess(m)
            if res == -1:
                r = m-1
            elif res == 1:
                l = m+1
        
        return m