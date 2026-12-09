"""
5. 169 Majority Element
https://leetcode.com/problems/169-majority-element/

Time:  O()
Space: O()
"""
from typing import List, Optional  # noqa: F401

class Solution:
	def solve(self, nums):
		# Solution 1: Hashmap
		# n = len(nums)
		# hm = {}
		# for i in nums:
		# 	if i in hm:
		# 		hm[i] += 1
		# 	else:
		# 		hm[i] = 1
		
		# for k, v in hm.items():
		# 	if v > (n//2):
		# 		return k
		# Solution 2: Boyre Moore Algo:
		candidate = None
		count = 0
		for num in nums:
		    if count == 0:
		        candidate = num

		    if num == candidate:
		        count += 1
		    else:
		        count -= 1
		
		return candidate


if __name__ == "__main__":
	s = Solution()

	tests = [
		([5], 5),
		([3, 2, 3], 3),
		([2, 2, 1, 1, 1, 2, 2], 2),
		([-1, -1, 2, 2, -1], -1),
		([0, 0, 0, 1, 2], 0),
		([1000000000, 1000000000, -1000000000], 1000000000),
		([-1000000000, -1000000000, 1000000000], -1000000000),
		([1, 2, 3, 1, 1, 4, 1], 1),
		([7, 7, 7, 7, 2, 3, 4, 5, 6], 7),
		([-5, 3, -5, 2, -5, 1, -5], -5),
		([0, -1, 0, -2, 0, 0, 3], 0),
		([999999999, 999999999, 999999999, -999999999, 1], 999999999),
		([-10, -10, -10, -10, 20, 30, 40], -10),
		([1, 2, 3, 4, 5, 6, 6, 6, 6, 6, 6], 6),
		([-1000000000, 1000000000, -1000000000, 1000000000, -1000000000], -1000000000),

		# Large test cases (maximum n = 5 * 10^4)
		([1000000000] * 25001 + [-1000000000] * 24999, 1000000000),
		([-1000000000] * 30000 + [1000000000] * 20000, -1000000000),
		([0] * 25001 + [1] * 24999, 0),
	]

	for i, (args, expected) in enumerate(tests, 1):
		result = s.solve(args)
		status = "PASS" if result == expected else "FAIL"
		print(f"Test {i}: {status} | got={result} expected={expected}")