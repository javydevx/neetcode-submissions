class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        min_price = float("inf")
        max_profit = 0

        for price in prices:
            min_price = min(min_price, price)
            max_profit = max(max_profit, price - min_price)
        
        return max_profit

        # max_profit = 0
        # left, right = 0, 1 # left=buy, right=sell

        # while right < len(prices):
        #     #profitable ?
        #     if prices[left] < prices[right]:
        #         profit = prices[right] - prices[left]
        #         max_profit = max(max_profit, profit)
        #     else:
        #         left = right
        #     right += 1
        
        # return max_profit

        # max_profit = 0
        # n = len(prices)

        # for i in range(n):
        #     curr_max = 0
        #     for j in range(i + 1, n):
        #         if prices[j] > prices[i]:
        #             curr_max = prices[j] - prices[i]
        #             max_profit = max(max_profit, curr_max)
        
        # return max_profit