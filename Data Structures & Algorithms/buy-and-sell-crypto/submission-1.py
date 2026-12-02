class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        left = 0
        max = 0
        for i in range(len(prices)-1):
            right = i + 1
            sum = prices[right]-prices[left]
            if max < sum: 
                max = sum
            elif prices[right] < prices[left]:
                left = right  
        return max        
            