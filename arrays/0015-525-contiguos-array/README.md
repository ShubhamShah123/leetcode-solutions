# 15. 525 Contiguous Array

**Difficulty:** Medium | **Topic:** Array, Hash Map, Prefix Sum | **Link:** [LeetCode](https://leetcode.com/problems/contiguous-array/)

## Problem
Given a binary array `nums` containing only `0`s and `1`s, find the maximum length of a contiguous subarray containing an equal number of `0`s and `1`s`.

**Constraints:**
- `1 <= nums.length <= 10^5`
- `nums[i]` is either `0` or `1`.

## My Approach
1. **First thought (brute force):**
   - Generate all possible contiguous subarrays.
   - Count the number of zeros and ones in each subarray.
   - If both counts are equal, update the maximum length.
   - Time complexity: O(n²) with running counts, or O(n³) if each subarray is recounted from scratch.

2. **Why it's not enough / what I noticed:**
   - Checking every possible subarray results in O(n²) time.
   - I noticed that the problem can be transformed into a Maximum Length Subarray Sum Equals K problem, where `k = 0`.
   - To achieve this, I converted every `0` into `-1` while keeping every `1` as `+1`.
   - This transformation makes finding an equal number of zeros and ones equivalent to finding a contiguous subarray whose sum is zero.

3. **Optimized idea:**
   - Use Prefix Sum + Hash Map to find the longest subarray with sum equal to zero.
   - Transform `0` into `-1` and `1` into `+1`.
   - Maintain a running prefix sum (`ans`).
   - Store the earliest index at which each prefix sum occurs in a hashmap.
   - If the same prefix sum appears again, the elements between those indices have a sum of zero.
   - Calculate the subarray length using `current_index - earliest_index` and update the maximum length.
   - If the running prefix sum is zero, update the maximum length to `i + 1`, accounting for subarrays starting at index `0`.
   - Store a prefix sum only if it has not appeared before, ensuring the longest possible subarray is found.

## Complexity
- **Time:** O(n) — Traverse the array once. Hashmap lookups and insertions take O(1) average time.
- **Space:** O(n) — The hashmap can store up to n distinct prefix sums. The transformed array also takes O(n) space if created separately. If the transformation is performed during traversal, only the hashmap requires O(n) auxiliary space.

## Edge Cases
- Single-element array: `[0]` → `0`.
- Single-element array: `[1]` → `0`.
- Array containing only zeros: `[0, 0, 0, 0]` → `0`.
- Array containing only ones: `[1, 1, 1, 1]` → `0`.
- Entire array is balanced: `[0, 1, 0, 1]` → `4`.
- Balanced subarray exists in the middle: `[1, 1, 0, 1, 0, 0, 1]` → `4`.

## Takeaways
- Learned the **Prefix Sum + Hash Map** pattern for finding the maximum-length subarray with a target sum of zero.
- Learned how to transform a problem into a familiar prefix sum problem.
- Converting `0` to `-1` and keeping `1` as `+1` allows equal counts of zeros and ones to cancel each other out.
- When the same prefix sum appears twice, the subarray between those indices has a sum of zero.
- For maximum-length subarray problems, store the earliest index of each prefix sum instead of its frequency.
- Initialize or handle the prefix sum of zero at index `-1` to account for subarrays starting at index `0`.