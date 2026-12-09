"""
6. 448 Find Numbers Disappeared in Array
https://leetcode.com/problems/448-find-numbers-disappeared-in-array/

Time:  O()
Space: O()
"""
from typing import List, Optional  # noqa: F401

class Solution:
	def solve(self, nums):
		# Approach 1: HashMap
		n = len(nums)
		# hm = {i: 0 for i in range(1, n+1)}
		# for ele in nums:
		# 	hm[ele] += 1
		# op = []
		# for k, v in hm.items():
		# 	if v == 0:
		# 		op.append(k)
		# 	else:
		# 		continue
		# return op

		# Approach 2: Set
		# set_B = set(nums)
		# set_A = set(range(1, n+1))
		# return list(set_A - set_B)

		# Approah 3: Sign Flipping
		for i in nums:
			nums[abs(i)-1] = -abs(nums[abs(i)-1])
		op = [i+1 for i,v in enumerate(nums) if v > 0]
		return op


if __name__ == "__main__":
	s = Solution()

	# (input, expected) pairs
	tests = [
		# Single element
		([1], []),

		# No missing numbers
		([1, 2, 3, 4, 5], []),

		# One missing number
		([1, 2, 2, 4, 5], [3]),

		# Multiple missing numbers
		([4, 3, 2, 7, 8, 2, 3, 1], [5, 6]),

		# All elements are identical
		([2, 2, 2, 2], [1, 3, 4]),

		# All elements are identical (first element)
		([1, 1, 1, 1, 1], [2, 3, 4, 5]),

		# All elements are identical (last element)
		([5, 5, 5, 5, 5], [1, 2, 3, 4]),

		# Missing first number
		([2, 3, 4, 4], [1]),

		# Missing last number
		([1, 2, 3, 3], [4]),

		# Missing consecutive numbers
		([1, 1, 4, 4, 5], [2, 3]),

		# Missing multiple numbers at beginning and end
		([3, 3, 4, 4, 5], [1, 2]),

		# Duplicates scattered throughout
		([1, 3, 3, 3, 5, 5], [2, 4, 6]),

		# Two elements
		([1, 1], [2]),

		# Two elements, both present
		([1, 2], []),

		# Reverse order, no duplicates
		([5, 4, 3, 2, 1], []),

		# Alternating duplicates
		([1, 2, 1, 2, 1, 2], [3, 4, 5, 6]),

		# Larger values with duplicates
		([6, 6, 6, 6, 2, 2], [1, 3, 4, 5]),

		# Maximum constraint: n = 100000
		([1] * 100000, list(range(2, 100001))),
	]

	for i, (args, expected) in enumerate(tests, 1):
		result = s.solve(args)
		status = "PASS" if result == expected else "FAIL"
		print(f"Test {i}: {status}")
		
