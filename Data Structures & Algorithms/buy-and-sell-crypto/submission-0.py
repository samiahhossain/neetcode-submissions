class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # looked at solution
        maxMoney = 0
        cheapest = prices[0]

        for sell in prices:
            maxMoney = max(maxMoney, sell - cheapest)
            cheapest = min(cheapest, sell)

        return maxMoney