class Solution(object):
    def majorityElementTwo(self, nums):
        n = len(nums)
        counti = n // 3
        freq = {}
        answer = []

        for i in range(n):
            if nums[i] in freq:
                freq[nums[i]] += 1
            else:
                freq[nums[i]] = 1

        for key in freq:
            if freq[key] > counti:
                answer.append(key)

        return answer