"""
9. 238 Product of array except self
https://leetcode.com/problems/238-product-of-array-except-self/

Time:  O()
Space: O()
"""
from typing import List, Optional  # noqa: F401

class Solution:
    def solve(self, nums):
        # Rename this method to match the LeetCode signature
        n = len(nums)
        prefix = [0] * (n+1)
        prefix[0] = 1
        
        suffix = [0] * (n+1)
        suffix[n] = 1

        ans = [0] * n

        for i in range(1,n+1):
            prefix[i] = prefix[i-1] * nums[i-1]

        for i in range(n-1,-1,-1):
            suffix[i] = suffix[i+1] * nums[i]

        for i in range(n):
            ans[i] = suffix[i+1] * prefix[i]

        return ans


if __name__ == "__main__":
    s = Solution()

    # (input, expected) pairs, include edge cases
    # (input, expected) pairs
    tests = [
        # LeetCode examples
        ([1, 2, 3, 4], [24, 12, 8, 6]),
        ([-1, 1, 0, -3, 3], [0, 0, 9, 0, 0]),

        # Minimum array length
        ([2, 3], [3, 2]),
        ([-2, 5], [5, -2]),

        # Single zero
        ([1, 2, 0, 4], [0, 0, 8, 0]),
        ([0, 5], [5, 0]),

        # Multiple zeros
        ([0, 0, 1, 2], [0, 0, 0, 0]),
        ([0, 0, 0], [0, 0, 0]),

        # Negative numbers
        ([-1, -2, -3, -4], [-24, -12, -8, -6]),
        ([-1, 2, -3, 4], [-24, 12, -8, 6]),

        # Repeated elements
        ([2, 2, 2, 2], [8, 8, 8, 8]),
        ([3, 3, 5], [15, 15, 9]),

        # Mixed positive and negative numbers
        ([-2, -1, 0, 1, 2], [0, 0, 4, 0, 0]),

        # Larger array
        ([1, 2, 3, 4, 5], [120, 60, 40, 30, 24]),
    ]

    for i, (args, expected) in enumerate(tests, 1):
        result = s.solve(args)
        status = "PASS" if result == expected else "FAIL"
        print(f"Test {i}: {status} | got={result} expected={expected}")
        
