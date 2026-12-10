class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        profit = 0
        start = prices[0]
        n = len(prices)

        for i in range(1, n):
            if prices[i] < prices[i-1]:
                profit += prices[i-1] - start
                start = prices[i]
            
        if start < prices[n-1]:
            profit+= prices[n-1]-start
        return profit

            