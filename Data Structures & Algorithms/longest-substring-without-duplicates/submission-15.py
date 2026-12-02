class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if len(s) < 1: 
            return 0
        dic : dict[str, int] = {}
        left = 0
        right = 0
        maximum = 1
        dic[s[0]] = 0
        for i in range(len(s)-1): 
            right = i + 1
            if (s[right] not in dic): 
                dic[s[right]] = right
                
            else:
                left = max(left,dic[s[right]]+1) 
                dic[s[right]] = right
            maximum = max(right-left+1,maximum)



        return (maximum)        

