"""
1. Two Sum
https://leetcode.com/problems/two-sum/

Time:  O(n)
Space: O(n)
"""
from typing import List, Optional  # noqa: F401


class Solution:
    def solve(self, nums: list[int], target: int):
        if not nums or len(nums) == 1: return -1
        hash_map = {}
        for i, num in enumerate(nums):
            c = target - nums[i]
            if c in hash_map:
                return [hash_map[c], i]
            hash_map[num] = i


if __name__ == "__main__":
    s = Solution()

    # (input, expected) pairs, include edge cases
    tests = [
        (([2, 7, 11, 15], 9), [0, 1]),
        (([3, 3], 6), [0, 1]),          # duplicates
        (([-1, -2, -3], -5), [1, 2]),   # negatives
    ]

    for i, (args, expected) in enumerate(tests, 1):
        result = s.solve(*args)
        status = "PASS" if result == expected else "FAIL"
        print(f"Test {i}: {status} | got={result} expected={expected}")
