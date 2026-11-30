class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        dic1 : dict[int,int] = {}
        n = []
        for i in range(len(nums)): 
            key = nums[i] 
            if key not in dic1: 
                dic1[key] = 1
            else:    
                dic1[key] += 1 
        
        n = sorted(dic1, key = dic1.get, reverse = True)
        return n[:k]           