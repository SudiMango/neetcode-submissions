class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        res = 0
        l = 0

        for r in range(len(prices)):
            res = max(res, prices[r] - prices[l])

            while prices[r] - prices[l] < 0:
                l += 1
                res = max(res, prices[r] - prices[l])

        return res