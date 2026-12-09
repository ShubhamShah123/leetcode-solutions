# 6. 448 Find Numbers Disappeared in Array

**Difficulty:** Easy | **Topic:** Array, Hash Map | **Link:** [LeetCode](https://leetcode.com/problems/find-all-numbers-disappeared-in-an-array/description/)

## Problem
<!-- Paraphrase the statement and list the constraints. -->

Given an array `nums` of length `n`, containing integers in the range `[1, n]`, find all numbers in that range that are missing from the array.

**Constraints:**
- `n == nums.length`
- `1 <= n <= 10^5`
- `1 <= nums[i] <= n`
- Each number can appear once or twice.

## My Approach
1. **First thought (brute force):**
   - Create a HashMap with keys from `1` to `n`, initialized to `0`.
   - Traverse `nums` and increment the count for each number.
   - Traverse the HashMap and collect keys whose count is still `0`.
   - Alternatively, use two sets: one containing `[1, n]` and another containing the elements in `nums`, then find their difference.

2. **Why it's not enough / what I noticed:**
   - Both approaches require O(n) additional space.
   - Since every number is guaranteed to be in the range `[1, n]`, each number can be mapped directly to an array index using `num - 1`.
   - This means the input array itself can be used to track which numbers are present, avoiding an additional tracking data structure.

3. **Optimized idea:**
   - Use **in-place sign marking**.
   - For every number in `nums`, calculate its corresponding index using `abs(num) - 1`.
   - Make the value at that index negative to indicate that the number has been seen.
   - Use `abs()` because an element may already have been made negative during an earlier iteration.
   - After marking, traverse the array. Every index that still contains a positive value represents a missing number (`index + 1`).
   - Return those missing numbers.

## Complexity
- **Time:** O(n) — One traversal for marking and another for collecting missing numbers.
- **Space:** O(1) auxiliary space — Modifies the input array directly. The returned output list is excluded.

## Edge Cases
- Array contains only one element: `[1]`.
- No numbers are missing: `[1, 2, 3, 4, 5]`.
- All elements are duplicates: `[2, 2, 2, 2]`.
- First or last number is missing.
- Multiple consecutive numbers are missing.
- Maximum constraint: `n = 100000`.

## Takeaways
- **Index marking pattern:** When array values are guaranteed to be in the range `[1, n]`, use each value to identify its corresponding index (`num - 1`).
- **In-place modification:** Use negative values as markers to track whether a number has appeared, avoiding an additional HashMap or Set.
- **Use `abs()` when marking:** Previously modified values may already be negative, but their original value is still needed to calculate the correct index.
- Always distinguish between the **index** and the **number represented by that index**: a positive value at index `i` means number `i + 1` is missing.