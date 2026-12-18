"""
16. 41 First Missing Positive
https://leetcode.com/problems/41-first-missing-positive/

Time:  O()
Space: O()
"""
from typing import List, Optional  # noqa: F401

class Solution:
	def solve(self, nums):
		# Rename this method to match the LeetCode signature
		# Approach 1: O(N) Space
		# if not nums: return 1
		# n = len(nums)        
		# bool_array = [False]*(n+2)
		# for i in nums:
		#     if i > n:
		#         continue
		#     if i > 0:
		#         bool_array[i] = True
		#     else:
		#         continue
		
		# for i in range(1,len(bool_array)+1):
		#     if bool_array[i] == False:
		#         return i
		#     else:
		#         continue
		# return 1

		# Approach 2
		n = len(nums)
		containsOne = False
		for i in range(n):
			if nums[i] == 1:
				containsOne = True
			if nums[i] <= 0 or nums[i] > n:
				nums[i] = 1
		
		if not containsOne:
			return 1
		for i in range(n):
			num = abs(nums[i])
			idx = num - 1
			if nums[idx] < 0:
				continue
			nums[idx] *= -1
		
		for i in range(n):
			if nums[i] > 0:
				return i+1
			
		return n+1


if __name__ == "__main__":
	s = Solution()

	# (args, expected)
	tests = [
		# Basic examples
		([1, 2, 0], 3),
		([3, 4, -1, 1], 2),
		([7, 8, 9, 11, 12], 1),

		# Minimum array size
		([1], 2),
		([2], 1),
		([0], 1),
		([-1], 1),

		# Smallest positive missing
		([2, 3, 4, 5], 1),
		([1, 3, 4, 5], 2),
		([1, 2, 4, 5], 3),

		# Consecutive positive numbers
		([1, 2, 3, 4, 5], 6),
		([1, 2, 3, 4, 5, 6, 7], 8),

		# Duplicates
		([1, 1, 2, 2], 3),
		([1, 2, 2, 3], 4),
		([2, 2, 2, 2], 1),
		([1, 1, 1, 1], 2),

		# Negative and zero values
		([-1, -2, 0, 1], 2),
		([-3, -2, -1, 0], 1),
		([0, 0, 1, 2], 3),
		([-5, 1, -10, 2], 3),

		# Unsorted arrays
		([4, 2, 1, 3], 5),
		([3, 1, 4, 2, 6], 5),
		([5, 3, 1, 2], 4),

		# Large positive and negative values
		([2147483647], 1),
		([-2147483648], 1),
		([1, 2147483647, -2147483648], 2),
		([2, 2147483647, -2147483648], 1),

		# Mixed values and duplicates
		([3, 4, -1, 1, 1, 2], 5),
		([7, 2, 3, 1, 5, 6, 4], 8),
		([0, -1, 2, 2, 1, 4], 3),
	]

	for i, (args, expected) in enumerate(tests, 1):
		result = s.solve(args)
		status = "PASS" if result == expected else "FAIL"
		print(f"Test {i}: {status} | got={result} expected={expected}")
		
