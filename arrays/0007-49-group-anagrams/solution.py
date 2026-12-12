"""
7. 49 Group Anagrams
https://leetcode.com/problems/49-group-anagrams/

Time:  O()
Space: O()
"""
from typing import List, Optional  # noqa: F401
import collections

class Solution:
	def solve(self, strs):
		# Rename this method to match the LeetCode signature
		if not strs: return [[]]
		if len(strs) == 1: return [strs]
		hash_map = collections.defaultdict(list)
		# char_list = [0]*26
		for s in strs:
			char_list = [0]*26
			for c in s:
				i = ord(c) - ord('a')
				char_list[i] += 1
			hash_map[tuple(char_list)].append(s)
		return list(hash_map.values())


if __name__ == "__main__":
	s = Solution()

	# (input, expected) pairs, include edge cases
	tests = [
		# (args, expected),
		(["eat","tea","tan","ate","nat","bat"], [["bat"],["nat","tan"],["ate","eat","tea"]]),
		([""], [[""]]),
		(["a"], [["a"]])
	]

	for i, (args, expected) in enumerate(tests, 1):
		result = s.solve(args)
		status = "PASS" if result == expected else "FAIL"
		print(f"Test {i}: {status} | got={result} expected={expected}")
		
