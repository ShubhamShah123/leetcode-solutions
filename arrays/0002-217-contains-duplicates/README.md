# 2. 217 Contains Duplicate

**Difficulty:** Easy | **Topic:** Array, Hash Map, Hash Set | **Link:** [LeetCode](https://leetcode.com/problems/contains-duplicate/)

## Problem

Given an integer array `nums`, determine whether any element appears at least twice.

- Return `True` if any duplicate exists.
- Return `False` if all elements are distinct.

**Constraints:**
- `1 <= nums.length <= 10^5`
- `-10^9 <= nums[i] <= 10^9`

## My Approach

1. **First thought (brute force):**
   - Use nested loops to compare every element with every other element.
   - If two elements match, return `True`.
   - Otherwise, return `False`.

2. **Why it's not enough / what I noticed:**
   - Nested loops result in O(n²) time complexity.
   - With up to 100,000 elements, this approach is inefficient.
   - We need a faster way to check whether an element has already appeared.

3. **Optimized idea:**
   - Use a Hash Set to keep track of previously visited elements.
   - Iterate through the array using a single loop.
   - Before inserting an element, check whether it already exists in the set.
   - If it exists, return `True` immediately.
   - Otherwise, insert it into the set.
   - If the loop finishes without finding a duplicate, return `False`.

## Complexity

- **Time:** O(n) average — Each element is visited at most once, with O(1) average set lookup and insertion.
- **Space:** O(n) — In the worst case, all elements are distinct and stored in the set.

## Edge Cases

- Single-element array: `[5]` → `False`
- All elements are distinct: `[1, 2, 3, 4]` → `False`
- All elements are identical: `[7, 7, 7]` → `True`
- Negative numbers: `[-1, -2, -1]` → `True`
- Minimum and maximum constraint values: `[-10^9, 10^9, -10^9]` → `True`
- Maximum array length (100,000 elements), with duplicates → `True`

## Takeaways

- Hash Sets provide O(1) average-time lookup and insertion.
- Use a set when you only need to track whether an element has appeared before.
- Use `enumerate()` when you need both the index and value while iterating.
- Return early as soon as a duplicate is found.
- Hash Set approach improves time complexity from O(n²) to O(n) compared to brute force.
- Converting a list to a set using `set(nums)` also takes O(n) average time and O(n) space.