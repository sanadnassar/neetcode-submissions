class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        max_price = 0
        min_price = 10000
        profit = 0

        for index, price in enumerate(prices):
            if (price <= min_price):
                min_price = price
            if (prices[index]-min_price > profit):
                profit = prices[index]-min_price
                
        return profit