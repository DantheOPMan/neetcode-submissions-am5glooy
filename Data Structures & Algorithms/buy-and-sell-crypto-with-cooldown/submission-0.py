class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        n = len(prices)
        dp1buy, dp1sell = 0, 0
        dp2buy = 0
        for i in range(n-1, -1, -1):
            dp_buy = max(dp1sell - prices[i], dp1buy)
            dp_sell = max(dp2buy + prices[i], dp1sell)
            dp2buy = dp1buy
            dp1buy, dp1sell = dp_buy, dp_sell

        return dp1buy