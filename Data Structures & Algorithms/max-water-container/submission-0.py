class Solution:
    def maxArea(self, heights: List[int]) -> int:
        i = 0 
        j = len(heights)-1 
        maxs = 0
        while j>i: 
            h = min(heights[i],heights[j])
            h = h*(j-i)
            if maxs < h:
                maxs = h
            if heights[i] > heights[j]:
                j-=1
            else: 
                i+=1 
        return maxs


