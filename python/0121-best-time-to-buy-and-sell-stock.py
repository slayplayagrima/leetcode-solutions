# LeetCode 121. Best Time to Buy and Sell Stock
# https://leetcode.com/problems/best-time-to-buy-and-sell-stock/
# Difficulty: Easy
# Language: Python3
# Submission: 2206948191
# Submitted: 2026-12-01 06:19:44 UTC
# Runtime: 52 ms, Memory: 28.5 MB

class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        min_price = prices[0]
        max_profit = 0
        for price in prices:
            profit = price - min_price
            max_profit = max(profit,max_profit)
            min_price = min(price, min_price)
        return max_profit
            
