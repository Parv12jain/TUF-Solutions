class Solution(object):
    def longestConsecutive(self, nums):
        myset = set(nums)
        longest = 0

        for i in myset:
            if i - 1 not in myset:
                current = i
                count = 1

                while current + 1 in myset:
                    current+=1
                    count+=1
                
                longest = max(count,longest)
            
        return longest
