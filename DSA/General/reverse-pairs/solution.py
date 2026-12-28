class Solution(object):
    def reversePairs(self, nums):

        def mergeSort(nums):
            # Base case
            if len(nums) <= 1:
                return nums, 0

            # Divide the array
            mid = len(nums) // 2

            left, left_count = mergeSort(nums[:mid])
            right, right_count = mergeSort(nums[mid:])

            count = left_count + right_count

            # Count reverse pairs using two pointers
            j = 0

            for i in range(len(left)):
                while j < len(right) and left[i] > 2 * right[j]:
                    j += 1

                count += j

            # Merge both sorted arrays
            merged = []
            i = 0
            j = 0

            while i < len(left) and j < len(right):
                if left[i] <= right[j]:
                    merged.append(left[i])
                    i += 1
                else:
                    merged.append(right[j])
                    j += 1

            # Add remaining elements
            merged.extend(left[i:])
            merged.extend(right[j:])

            return merged, count

        sorted_array, count = mergeSort(nums)

        return count