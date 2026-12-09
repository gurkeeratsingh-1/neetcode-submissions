class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        max_prof = 0
        for i in range (len(prices)-1):
            max_prof = max(max_prof, (max(prices[i+1:]) - prices[i]))
        return max_prof
        