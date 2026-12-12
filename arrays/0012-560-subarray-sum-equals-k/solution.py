"""
12. 560 Subarray Sum equals K
https://leetcode.com/problems/560-subarray-sum-equals-k/

Time:  O()
Space: O()
"""
from typing import List, Optional  # noqa: F401

class Solution:
	def solve(self, nums, k):
		# Rename this method to match the LeetCode signature
		n = len(nums)

		prefix_sum = 0
		count = 0
		hash_map = {0: 1}

		for num in nums:
			prefix_sum += num
			temp = prefix_sum - k
			if temp in hash_map:
				count += hash_map[temp]
			hash_map[prefix_sum] = hash_map.get(prefix_sum, 0) + 1
		return count



if __name__ == "__main__":
	s = Solution()

	tests = [
		# LeetCode examples
		([1, 1, 1], 2, 2),
		([1, 2, 3], 3, 2),

		# Single-element arrays
		([5], 5, 1),
		([5], 0, 0),
		([-5], -5, 1),

		# Entire array sums to k
		([1, 2, 3], 6, 1),
		([2, 3, 4], 9, 1),

		# No valid subarray
		([1, 2, 3], 10, 0),
		([1, 1, 1], 5, 0),

		# Negative numbers
		([-1, -1, 1], -1, 3),
		([-1, -2, -3], -3, 2),
		([1, -1, 1], 1, 3),
		([1, -1, 0], 0, 3),

		# Mixed positive and negative numbers
		([1, -1, 0], 0, 3),
		([3, 4, -7, 1, 3, 3, 1, -4], 7, 4),
		([2, -1, 2], 3, 1),

		# Repeated prefix sums
		([0, 0, 0], 0, 6),
		([0, 0, 0, 0], 0, 10),
		([1, -1, 1, -1], 0, 4),

		# Zero as target
		([1, 2, -3, 3], 0, 2),
		([0, 1, 0, 1], 1, 6),

		# Negative target
		([1, -1, -1], -2, 1),
		([-2, -1, 2, 1], -1, 2),

		# Larger values within constraints
		([1000, 1000, -1000, -1000], 0, 2),
		([1000, -1000, 1000, -1000], 0, 4),
		([1000, 1000, 1000], 2000, 2),

		# Target outside possible subarray sum
		([1, 2, 3], 10**7, 0),
		([-1000, -1000, -1000], -(10**7), 0),
	]

	for i, (args, k, expected) in enumerate(tests, 1):
		result = s.solve(args, k)
		status = "PASS" if result == expected else "FAIL"
		print(f"Test {i}: {status} | got={result} expected={expected}")
		
