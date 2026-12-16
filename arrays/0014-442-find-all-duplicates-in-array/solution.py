"""
14. 442 Find All Duplicates in Array
https://leetcode.com/problems/442-find-all-duplicates-in-array/

Time:  O()
Space: O()
"""
from typing import List, Optional  # noqa: F401

class Solution:
    def solve(self, nums):
        # Rename this method to match the LeetCode signature
        n = len(nums)
        output = []
        for i in nums:
            ind = abs(i) - 1
            if nums[ind] < 0:
                output.append(abs(i))
            else:
                nums[ind] = -nums[ind]
        return output


if __name__ == "__main__":
    s = Solution()

    # (input, expected) pairs, include edge cases
    tests = [
        # Example test cases
        ([4, 3, 2, 7, 8, 2, 3, 1], [2, 3]),
        ([1, 1, 2], [1]),
        ([1], []),

        # Edge cases
        ([1, 2], []),                    # No duplicates, minimum n
        ([1, 1], [1]),                    # Minimum n, duplicate
        ([1, 2, 2], [2]),                 # Duplicate at the end
        ([1, 1, 2, 2], [1, 2]),           # All elements duplicated
        ([1, 2, 3, 4, 5], []),            # No duplicates
        ([5, 4, 3, 2, 1, 5], [5]),       # Duplicate at beginning and end
        ([3, 3, 1, 2], [3]),              # Duplicate at beginning
        ([4, 3, 2, 1, 4, 3], [4, 3]),    # Multiple duplicates

        # Larger arrays
        ([1, 2, 3, 4, 5, 6, 7, 8, 8], [8]),
        ([1, 2, 3, 4, 5, 6, 7, 7, 8, 8], [7, 8]),
        ([10, 9, 8, 7, 6, 5, 4, 3, 2, 1, 10, 9], [10, 9]),
    ]

    for i, (args, expected) in enumerate(tests, 1):
        result = s.solve(args)
        status = "PASS" if result == expected else "FAIL"
        print(f"Test {i}: {status} | got={result} expected={expected}")
        
