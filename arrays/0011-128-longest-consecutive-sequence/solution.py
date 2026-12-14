"""
11. 128 Longest Consecutive Sequence
https://leetcode.com/problems/128-longest-consecutive-sequence/

Time:  O()
Space: O()
"""
from typing import List, Optional  # noqa: F401

class Solution:
    def solve(self, nums):
        # Rename this method to match the LeetCode signature
        hash_set = set(nums)
        longest = 0
        for num in hash_set:
            cnt = 1
            if num - 1 not in hash_set:
                while(num + 1 in hash_set):
                    cnt += 1
                    num = num + 1
                longest = max(longest, cnt)
              
        return longest


if __name__ == "__main__":
    s = Solution()

    # (input, expected) pairs
    tests = [
        # Examples
        ([100, 4, 200, 1, 3, 2], 4),
        ([0, 3, 7, 2, 5, 8, 4, 6, 0, 1], 9),
        ([1, 0, 1, 2], 3),

        # Edge cases
        ([], 0),                          # Empty array
        ([1], 1),                         # Single element
        ([5, 5, 5, 5], 1),               # All duplicates
        ([1, 2, 3, 4, 5], 5),             # Already consecutive
        ([5, 4, 3, 2, 1], 5),             # Reverse consecutive
        ([10, 20, 30, 40], 1),            # No consecutive elements
        ([1, 3, 5, 7, 9], 1),             # Only odd numbers

        # Duplicate and sequence combinations
        ([1, 2, 2, 3, 3, 4, 4], 4),
        ([1, 2, 3, 10, 11, 12, 13], 4),
        ([5, 6, 7, 1, 2, 3, 4], 7),

        # Negative numbers
        ([-1, -2, -3, -4, -5], 5),
        ([-5, -3, -2, -1, 0, 1], 5),
        ([-10, -20, -30, -40], 1),
        ([-2, -1, 0, 1, 2], 5),

        # Mixed positive and negative numbers
        ([-10, 0, 10, 1, 2, 3], 4),
        ([-3, -2, -1, 5, 6, 7, 8], 4),

        # Large values within constraints
        ([-10**9, -10**9 + 1, -10**9 + 2], 3),
        ([10**9 - 2, 10**9 - 1, 10**9], 3),
        ([-10**9, 10**9], 1),

        # Longer sequences
        (list(range(100)), 100),
        (list(range(-500, 500)), 1000),
    ]

    for i, (args, expected) in enumerate(tests, 1):
        result = s.solve(args)
        status = "PASS" if result == expected else "FAIL <----"
        print(f"Test {i} | got={result} expected={expected} | {status} ")
        
