"""
15. 525 Contiguos Array
https://leetcode.com/problems/525-contiguos-array/

Time:  O()
Space: O()
"""
from typing import List, Optional  # noqa: F401

class Solution:
    def solve(self, nums):
        # Rename this method to match the LeetCode signature
        nums = [1 if i == 1 else -1 for i in nums]
        mp = {}
        ans, maxLength = 0, 0
        for i in range(len(nums)):
            ans += nums[i]
            if ans == 0:
                maxLength = max(maxLength, i+1)
            if ans in mp:
                length = i - mp[ans]
                maxLength = max(maxLength, length)        
            else:
                mp[ans] = i
        return maxLength


if __name__ == "__main__":
    s = Solution()

    # (input, expected) pairs
    tests = [
        # LeetCode examples
        ([0, 1], 2),
        ([0, 1, 0], 2),

        # Edge cases
        ([0], 0),                       # Single zero
        ([1], 0),                       # Single one
        ([0, 0], 0),                    # No balanced subarray
        ([1, 1], 0),                    # No balanced subarray
        ([0, 1, 0, 1], 4),             # Entire array is balanced
        ([1, 0, 1, 0], 4),             # Entire array is balanced

        # All zeros or all ones
        ([0, 0, 0, 0, 0], 0),
        ([1, 1, 1, 1, 1], 0),

        # Multiple balanced subarrays
        ([0, 1, 0, 1, 1, 0], 6),
        ([0, 0, 1, 1, 0, 1], 6),
        ([1, 1, 0, 0, 1, 0, 1, 0], 8),

        # Balanced subarray in the middle
        ([1, 1, 0, 1, 0, 0, 1], 6),
        ([0, 0, 1, 1, 1, 0, 0], 6),

        # Balanced subarray at the beginning or end
        ([0, 1, 1, 1, 0], 2),
        ([1, 0, 0, 0, 1], 2),

        # Longer arrays
        ([0, 0, 1, 1, 0, 0, 1, 1, 0, 1], 10),
        ([1, 1, 1, 0, 0, 0, 1, 0], 8),
    ]

    for i, (args, expected) in enumerate(tests, 1):
        result = s.solve(args)
        status = "PASS" if result == expected else "FAIL"
        print(f"Test {i}: {status} | got={result} expected={expected}")
        
