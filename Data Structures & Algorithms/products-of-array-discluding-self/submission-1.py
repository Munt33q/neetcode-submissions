class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        #prefix product
        pnum = [1] * len(nums)
        temp = 1
        for i in range(len(nums)):
            pnum[i] = temp
            temp *= nums[i] 
        #suffix product
        snum = [1] *len(nums) 
        temp = 1
        for i in range(len(nums) -1, -1, -1):
            snum[i] = temp
            temp *=nums[i]

        output = []

        for i in range(len(nums)):
            output.append(snum[i]*pnum[i])
        return output

