class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        maxProfit = 0
        left = 0
        right = 0

        while right < len(prices):
            diff = prices[right] - prices[left]
            if diff < 0:
                left += 1
            else:
                maxProfit = max(diff, maxProfit)
                right += 1
        return maxProfit