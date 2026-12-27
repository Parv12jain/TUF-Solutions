class Solution:
    def findMissingRepeatingNumbers(self, nums):
        n = len(nums)
        freq = {}

        for i in range(0,n):
            if nums[i] in freq:
                freq[nums[i]] += 1
            else:
                freq[nums[i]] = 1

        for i in range(0,n+1):
            if i not in freq:
                missing = i
            elif freq[i] == 2:
                repeated = i
            
        return(repeated,missing)