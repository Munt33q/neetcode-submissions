class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums: 
            return 0
        S = set(nums)
        L = sorted(S)
        Sum = 1 
        left = 0
        for i in range(len(L)-1): 
            right = i+1
            if L[right] - L[right-1] == 1: 
                Sum = max(Sum, right-left+1)
            else: 
                left = right
        return Sum

