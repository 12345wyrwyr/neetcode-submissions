class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        low = 0
        high = 0
        result = 0
        for i in range(len(prices)):
            if prices[i] > prices[high]:
                high = i
            elif prices[i] < prices[low]:
                low = i
                high = i
            if prices[high]-prices[low] > result:
                result = prices[high]-prices[low]
        return result