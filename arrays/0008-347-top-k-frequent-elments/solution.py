"""
8. 347 Top K Frequent Elments
https://leetcode.com/problems/347-top-k-frequent-elments/

Time:  O()
Space: O()
"""
from typing import List, Optional  # noqa: F401
from heapq import heapify, heappush, heappop

class Solution:
    def solve(self, nums, k):
        # Rename this method to match the LeetCode signature
        hash_map = {}
        for num in nums:
            hash_map[num] = hash_map.get(num, 0) + 1
        # Approach 1 : Using HEAP
        
        # Creating Heap
        # heap = []
        # for key, value in hash_map.items():
        #     if len(heap) < k:
        #         heappush(heap, [value, key])
        #     elif value > heap[0][0]:
        #         heappop(heap)
        #         heappush(heap, [value, key])
        # return [v[1] for v in heap]

        # Approach 2: Bucket Sort
        buckets = [[] for _ in range(len(nums) + 1)]

        for key, value in hash_map.items():
            buckets[value].append(key)
        
        result = []
        for i in range(len(buckets)-1, 0, -1):
            for num in buckets[i]:
                result.append(num)

                if len(result) == k:
                    return result


if __name__ == "__main__":
    s = Solution()

    # (input, expected) pairs, include edge cases
    # (input, expected) pairs, include edge cases
    tests = [
        # Basic examples
        (([1, 1, 1, 2, 2, 3], 2), [1, 2]),
        (([1], 1), [1]),
        (([1, 2, 1, 2, 1, 2, 3, 1, 3, 2], 2), [1, 2]),

        # All elements have the same frequency
        (([1, 2, 3, 4], 2), [1, 2, 3, 4][:2]),

        # One element has a significantly higher frequency
        (([5, 5, 5, 5, 1, 2, 3], 1), [5]),

        # Negative numbers
        (([-1, -1, -1, 2, 2, 3], 2), [-1, 2]),

        # Mixed positive and negative numbers
        (([-5, -5, 4, 4, 4, 3, 3, 2], 2), [4, -5]),

        # k equals the number of unique elements
        (([1, 1, 2, 2, 3, 3], 3), [1, 2, 3]),

        # Large frequency difference
        (([7, 7, 7, 7, 7, 8, 8, 9, 10], 2), [7, 8]),

        # Multiple elements sharing the same frequency
        (([1, 1, 2, 2, 3, 3, 4, 4, 4], 2), [4, 1]),

        # k = 1, most frequent element
        (([10, 10, 10, 20, 20, 30], 1), [10]),
    ]

    for i, (args, expected) in enumerate(tests, 1):
        result = s.solve(*args)
        status = "PASS" if result == expected else "FAIL"
        print(f"Test {i}: {status} | got={result} expected={expected}")
        
