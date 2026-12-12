class Solution:
    def trap(self, height: List[int]) -> int:
        i = 0
        j = i + 1
        h = 0 
        temp = 0
        total = 0
        peak = height.index(max(height))

        while j <= peak: 
            if height[i] == 0:
                i+= 1
                j+=1
            elif height[i] > height[j]:
                temp += height[j]
                j+=1
            else: 
                total+= abs((min(height[i],height[j])*(j-i-1))-temp)
                i = j 
                j += 1
                temp = 0
        i = len(height)-1
        j = i - 1 
        temp = 0
        while j>=peak: 
            if height[i] == 0: 
                i-=1 
                j-=1
            elif height[i] > height[j]: 
                temp += height[j]
                j-=1 
            else: 
                total += abs(min(height[i],height[j])*(i-j-1)-temp)
                i = j
                j -= 1
                temp = 0
        return total        
            
             


                       