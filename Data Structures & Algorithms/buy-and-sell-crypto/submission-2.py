class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # brute force - try every possible combo and return the max; O(n*2) time, O(1) space
        # optimized: 
        maxProfit = 0
        minPrice = prices[0]

        for idx, price in enumerate(prices):
            if idx == 0:
                continue
            minPrice = min(price, minPrice)
            maxProfit = max(maxProfit, price - minPrice)
        return maxProfit