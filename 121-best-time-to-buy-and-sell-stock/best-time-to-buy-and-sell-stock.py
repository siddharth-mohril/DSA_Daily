class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        best = 0
        L = 0
        R = 1

        while R < len(prices):

            if prices[R] < prices[L]:
                L = R

            if best < prices[R] - prices[L]:
                best = prices[R]- prices[L]
            
            R += 1

        return best
        