class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        
        #keep a seen hashmap
        #see if complement is in seen

        seen = {} #empty hashmap, holds the number and the index

        for i, n in enumerate(nums): 
            complement = target - n
            if complement in seen:
                return[seen[complement], i]
            seen[n] = i
        
        
