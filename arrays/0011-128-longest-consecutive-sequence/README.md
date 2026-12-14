# 11. 128 Longest Consecutive Sequence

**Difficulty:** Medium | **Topic:** Array, Hash Map | **Link:** [LeetCode](https://leetcode.com/problems/longest-consecutive-sequence/)

## Problem

Given an unsorted array of integers `nums`, return the length of the longest consecutive elements sequence.

- The sequence elements must be consecutive integers.
- The elements do not need to appear consecutively in the original array.
- The solution must run in O(n) time.

**Constraints:**
- `0 <= nums.length <= 10^5`
- `-10^9 <= nums[i] <= 10^9`

## My Approach

1. **First thought (brute force):**
   - Iterate through each element and treat it as the starting point of a sequence.
   - Use a `while` loop to check whether the next consecutive number (`x + 1`) exists in the array.
   - Increment the count until the next number is not found.
   - Keep track of the maximum sequence length.

2. **Why it's not enough / what I noticed:**
   - The `in` operator on a Python list takes O(n) time because it performs a linear search.
   - For every element, the `while` loop can iterate up to O(n) times, and each membership check costs O(n).
   - This results in O(n³) worst-case time complexity.
   - Repeatedly checking the same elements also creates unnecessary work.

3. **Optimized idea:**

   **Approach 2: Sorting**
   - Sort the array using `nums.sort()`.
   - Iterate through the sorted array and compare each element with the previous element.
   - If the difference is 1, increment the current sequence count.
   - If the elements are duplicates, skip them without resetting the count.
   - Otherwise, reset the current count to 1.
   - Maintain the maximum sequence length.

   **Approach 3: Hash Set (Optimal)**
   - Convert the array into a set to eliminate duplicates and achieve O(1) average-time membership checks.
   - Iterate through the set and check whether `num - 1` exists.
   - If it exists, the current number is not the beginning of a sequence, so skip it.
   - If it does not exist, the current number is the starting point of a sequence.
   - Use a `while` loop to count consecutive numbers (`num + 1`) present in the set.
   - Update the maximum sequence length.

## Complexity

### Approach 1: Brute Force

- **Time:** O(n³) — Outer loop O(n), up to O(n) while-loop iterations, and O(n) for each list membership check.
- **Space:** O(1) — Uses only a fixed number of variables.

### Approach 2: Sorting

- **Time:** O(n log n) — Sorting takes O(n log n), followed by an O(n) traversal.
- **Space:** O(n) worst case — Python's Timsort may require O(n) auxiliary space.

### Approach 3: Hash Set

- **Time:** O(n) average — Set creation takes O(n), and each number is processed at most once during sequence expansion.
- **Space:** O(n) — The hash set stores up to n unique elements.

## Edge Cases

- Empty array: `[]` → `0`
- Single element: `[1]` → `1`
- All duplicate elements: `[5, 5, 5, 5]` → `1`
- No consecutive elements: `[10, 20, 30, 40]` → `1`
- Already consecutive elements: `[1, 2, 3, 4, 5]` → `5`
- Reverse-sorted consecutive elements: `[5, 4, 3, 2, 1]` → `5`
- Negative numbers: `[-5, -3, -2, -1, 0, 1]` → `6`
- Mixed positive and negative numbers: `[-3, -2, -1, 5, 6, 7, 8]` → `4`
- Duplicates within a consecutive sequence: `[1, 2, 2, 3, 3, 4]` → `4`
- Large boundary values: `[-10^9, -10^9 + 1, -10^9 + 2]` → `3`

## Takeaways

- Python list membership (`in`) takes O(n) time, whereas set membership takes O(1) average time.
- Sorting can simplify sequence detection but costs O(n log n).
- A hash set eliminates duplicates and provides efficient membership checks.
- The key optimization is identifying sequence starting points using `num - 1 not in hash_set`.
- Only expand sequences from their smallest elements to avoid redundant traversal.
- Nested loops do not necessarily mean O(n²) or worse if each element is processed only a constant number of times across all iterations.
- Hash sets are useful when a problem involves repeated lookups, duplicate elimination, or checking whether a value exists.

**Key Pattern:** Hash Set + Sequence Starting Point Detection.