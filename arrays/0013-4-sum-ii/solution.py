"""
13. 4 Sum II
https://leetcode.com/problems/4-sum-ii/

Time:  O()
Space: O()
"""
from typing import List, Optional  # noqa: F401

class Solution:
	def solve(self, nums1, nums2, nums3, nums4):
		n = len(nums1)

		hashmap = {}
		output = 0

		for i in range(n):
			for j in range(n):
				temp = nums1[i] + nums2[j]
				hashmap[temp] = hashmap.get(temp, 0) + 1
		
		for i in range(n):
			for j in range(n):
				temp = 0 - (nums3[i] + nums4[j])
				if temp in hashmap:
					output += hashmap[temp]
				
		return output


if __name__ == "__main__":
	s = Solution()

	# (input, expected) pairs, include edge cases
	tests = [
		# Basic cases: n = 1
		(([0], [0], [0], [0]), 1),
		(([1], [2], [3], [4]), 0),
		(([1], [-1], [2], [-2]), 1),

		# Duplicate values: n = 2
		(([1, 1], [-1, -1], [0, 0], [0, 0]), 16),

		# Positive and negative values: n = 2
		(([-1, 2], [-2, 1], [1, -1], [2, -2]), 2),

		# Multiple pairs producing the same sum: n = 3
		(([1, 2, 3], [-1, -2, -3], [0, 0, 0], [0, 0, 0]), 27),

		# Mixed values with repeated sums: n = 3
		(([0, 1, -1], [0, -1, 1], [1, -1, 0], [-1, 1, 0]), 19),

		# All zeros: maximum n = 200
		(([0] * 200, [0] * 200, [0] * 200, [0] * 200), 1600000000),

		# Maximum positive and negative values
		(([2**28] * 200, [2**28] * 200,
		[-2**28] * 200, [-2**28] * 200), 1600000000),

		# Maximum n with no valid combinations
		(([1] * 200, [1] * 200, [1] * 200, [1] * 200), 0),
	]

	for i, (args, expected) in enumerate(tests, 1):
		result = s.solve(*args)
		status = "PASS" if result == expected else "FAIL"
		print(f"Test {i}: {status} | got={result} expected={expected}")
		
