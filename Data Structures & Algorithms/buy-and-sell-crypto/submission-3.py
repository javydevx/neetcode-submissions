class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        max_profit = 0
        n = len(prices)

        for i in range(n):
            curr_max = 0
            for j in range(i + 1, n):
                if prices[j] > prices[i]:
                    curr_max = prices[j] - prices[i]
                    max_profit = max(max_profit, curr_max)
        
        return max_profit