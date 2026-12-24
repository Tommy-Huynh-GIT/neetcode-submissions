class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        """
        use a set to have unique number (hashsets avg look up O(1))
        from there go through every number and check the sequences
        for example : [100,4,200,1,3,2]
        check if 100 has a left neighbour by doing is n - 1 in nums, if not that means its the start of the sequence and we can start counting up until we stop, we should have a variable that holds this max number for now and return it in the end
        """
        #turn the list into a set
        numSet = set(nums)
        longest = 0

        for n in nums:
            if (n - 1) not in numSet: #the beginning of the sequence
                length = 0 #resets beginning of every sequence
                while(n + length) in numSet:
                    length += 1 #local count
                longest = max(longest,length)

        return longest
                


 