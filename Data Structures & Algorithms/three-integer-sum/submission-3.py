class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        #empty list to store the triplets
        l = []
        #sorted nums array
        nums = sorted(nums)
        #intial variables
        i = 0

        for i in range(len(nums)-2):
            if i > 0 and nums[i] == nums[i-1]:
                continue

            j = len(nums)-1
            k = i+1

            while k<j:
                temp = nums[i] + nums[j] + nums[k]

                if temp < 0:
                    k+=1

                elif temp > 0:
                    j-=1

                if temp == 0:
                    l.append([nums[i],nums[k],nums[j]])
                    k += 1
                    j -= 1 
                    while nums[k] == nums[k-1] and k<j:
                        k += 1

        return l