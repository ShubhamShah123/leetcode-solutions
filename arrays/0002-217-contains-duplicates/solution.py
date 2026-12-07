"""
2. 217 Contains Duplicates
https://leetcode.com/problems/217-contains-duplicates/

Time:  O()
Space: O()
"""
from typing import List, Optional  # noqa: F401

class Solution:
	def solve(self, nums: list[int]):
		# Rename this method to match the LeetCode signature
		if not nums or len(nums) == 1: return False
		temp_set = set()

		for i, num in enumerate(nums):
			if num in temp_set:
				print(f"Duplicate found: {num} at index {i}")
				return True

			temp_set.add(num)

		return False
		# temp_set = set()
		# for num in nums:
		# 	if num in temp_set:
		# 		return True
		# 	temp_set.add(num)
		# return False



if __name__ == "__main__":
	s = Solution()

	# (input, expected) pairs, include edge cases
	tests = [
		(([1, 2, 3, 1],), True),  # duplicate at beginning and end
		(([1, 2, 3, 4],), False),  # all elements distinct
		(([1, 1, 1, 3, 3, 4, 3, 2, 4, 2],), True),  # multiple duplicates
		(([1000000000, -1000000000, 0, 1000000000],), True),  # constraint boundaries
		(([-1000000000, -999999999, 0, 999999999, 1000000000],), False),  # negative and positive values
		(([5],), False),  # single element
		(([7, 7],), True),  # two identical elements
		(([-1, -2, -3, -4, -5],), False),  # all negative, distinct
		(([0, 0, 0, 0, 0],), True),  # all elements identical
		(([100, 200, 300, 400, 500, 600, 100],), True),  # duplicate separated by several elements
		(([i % 50000 for i in range(100000)],), True),  # maximum array length, 50,000 unique values repeated twice
	]


	for i, (args, expected) in enumerate(tests, 1):
		result = s.solve(*args)
		status = "PASS" if result == expected else "FAIL"
		print(f"Test {i}: {status} | got={result} expected={expected}\n")
		
