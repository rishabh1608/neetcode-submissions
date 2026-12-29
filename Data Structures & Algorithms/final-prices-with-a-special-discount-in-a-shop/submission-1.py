class Solution:
    def finalPrices(self, prices: List[int]) -> List[int]:
        stack =[]
        res = prices[:]

        for i, x in enumerate(prices):
            while stack and x <= prices[stack[-1]]:
                res[stack.pop()] -= x
            stack.append(i)
        return res
