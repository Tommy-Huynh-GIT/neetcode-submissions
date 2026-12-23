class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        #Goal is to return an output array
        #prefix postfix algo 

        #make a result array
        res = [1] * (len(nums))
        # nums [1,2,3,4]
        # res [1, ] , prefix = 1, res[1,1], prefix = 2, res[1,1,2], prefix = 6, res[1,1,2,6], postfix = 1, res=[1,1,2,6], postfix = 4, res = [1,1,8,6], postfix = 4x3=12, res=[1,12,8,6], posfix = 12x2=24 res[24,12,8,6]

        prefix = 1
        #why not over res (we want to go over positions and not the values
        for i in range(len(nums)): 
            res[i] = prefix
            prefix *= nums[i]
        postfix = 1
        for i in range(len(nums) - 1, -1, -1):
            res[i] *= postfix
            postfix *= nums[i] 
        
        return res