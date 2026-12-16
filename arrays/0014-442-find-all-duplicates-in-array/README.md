# 14. 442 Find All Duplicates in Array

**Difficulty:** Medium | **Topic:** Array, Hash Map | **Link:** [LeetCode](https://leetcode.com/problems/442-find-all-duplicates-in-an-array/)

## Problem
Given an integer array `nums` of length `n`, where each element is between `1` and `n` and appears at most twice, return all elements that appear exactly twice.

**Constraints:**
- `1 <= nums.length <= 10^5`
- `1 <= nums[i] <= n`
- Each element appears once or twice.
- Must achieve O(n) time and O(1) auxiliary space, excluding output space.

## My Approach
1. **First thought (brute force):**
   - Use nested loops to compare every element with the remaining elements.
   - If a duplicate is found, append it to the output.
   - Time complexity: O(n²), Space complexity: O(1), excluding output.

2. **Why it's not enough / what I noticed:**
   - Nested loops require comparing elements repeatedly, resulting in O(n²) time.
   - Since every number is between `1` and `n`, each number can represent an array index.
   - Python uses zero-based indexing, so the corresponding index is `num - 1`.
   - We can use the sign of the value at that index to track whether a number has already been visited.

3. **Optimized idea:**
   - Use in-place negative marking to identify duplicates without an additional hash set.
   - Iterate through the array and calculate the corresponding index using `abs(num) - 1`.
   - If the value at that index is positive, negate it to mark the number as visited.
   - If the value is already negative, the current number is a duplicate, so append its absolute value to the output.
   - Use `abs()` because the original array values may have already been negated during traversal.

## Complexity
- **Time:** O(n) — Traverse the array once, performing constant-time operations for each element.
- **Space:** O(1) auxiliary space — Modify the input array in place without using an additional data structure. Excluding the output list, which requires O(k) space, where k is the number of duplicates.

## Edge Cases
- Array with only one element: `[1]` → `[]`.
- Array with no duplicates: `[1, 2, 3, 4, 5]` → `[]`.
- Array where every element appears twice: `[1, 1, 2, 2]` → `[1, 2]`.
- Array with multiple duplicates: `[4, 3, 2, 7, 8, 2, 3, 1]` → `[2, 3]`.
- Minimum-length array with a duplicate: `[1, 1]` → `[1]`.

## Takeaways
- Learned the **In-place Negative Marking** pattern.
- When array values are restricted to the range `[1, n]`, values can be mapped to array indices using `num - 1`.
- The sign of an array element can be used as a visited marker.
- `abs()` is important when array values are modified during traversal.
- In-place marking can replace an additional hash set and achieve O(n) time with O(1) auxiliary space.