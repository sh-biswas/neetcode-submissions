class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # brute force - try every possible combo and return the max; O(n*2) time, O(1) space
        # optimized: 1 pass, track minimum price and max profit as you go through the array
        maxProfit = 0
        minPrice = prices[0]

        for idx, price in enumerate(prices):
            if idx == 0:
                continue
            maxProfit = max(maxProfit, price - minPrice)
            minPrice = min(price, minPrice)
        return maxProfit