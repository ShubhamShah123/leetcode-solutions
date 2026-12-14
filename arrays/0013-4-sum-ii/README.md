# 13. 4 Sum II

**Difficulty:** Medium | **Topic:** Array, Hash Map | **Link:** [LeetCode](https://leetcode.com/problems/4-sum-ii/)

## Problem

Given four integer arrays of equal length `n`, count the number of index combinations `(i, j, k, l)` such that:

`nums1[i] + nums2[j] + nums3[k] + nums4[l] == 0`

**Constraints:**
- All four arrays have equal length.
- `1 <= n <= 200`
- `-2^28 <= nums[i] <= 2^28`

## My Approach

1. **First thought (brute force):**
   - Use four nested loops to generate every possible combination of elements from the four arrays.
   - Check whether their sum equals zero and increment the output counter.
   - Time complexity: `O(n^4)`.

2. **Why it's not enough / what I noticed:**
   - Four nested loops result in `n^4` combinations, which is inefficient.
   - I noticed that the equation can be rearranged:
     `a + b + c + d = 0`
     becomes `a + b = -(c + d)`.
   - This allows me to split the problem into two pairs instead of checking all four elements together.

3. **Optimized idea:**
   - Create a hashmap to store the frequency of every possible sum of `nums1[i] + nums2[j]`.
   - Use the sum as the key and its frequency as the value.
   - Iterate through every possible pair from `nums3` and `nums4`.
   - Calculate the complementary sum `-(nums3[i] + nums4[j])`.
   - If the complementary sum exists in the hashmap, add its frequency to the output counter.
   - Store frequencies rather than individual pairs to correctly account for duplicate sums and index combinations.

## Complexity

- **Time:** `O(n^2)` – Generate `n²` pair sums and perform `n²` hashmap lookups. Hashmap operations are O(1) on average.
- **Space:** `O(n^2)` – The hashmap stores at most `n²` distinct pair sums.

## Edge Cases

- All four arrays contain zeros – verifies that all valid index combinations are counted.
- Duplicate elements and duplicate pair sums – verifies frequency counting.
- No valid combinations – output should be `0`.
- Positive and negative values – verifies complementary sum calculation.
- Multiple index combinations producing the same sum – ensures tuples are counted individually.
- Maximum input size (`n = 200`) – verifies performance and large output handling.
- Maximum positive and negative element values – verifies handling of large pair sums.

## Takeaways

- **Hashmap + Frequency Counting:** Store the frequency of calculated sums instead of storing individual pairs.
- **Complementary Sum Pattern:** Transform a multi-element sum problem into two smaller pair-sum problems.
- **Meet in the Middle:** Split a problem into smaller groups to reduce brute-force complexity.
- **Duplicate Handling:** Count frequencies because the problem asks for index combinations, not unique value combinations.
- **Optimization:** Reduced time complexity from `O(n^4)` to `O(n^2)` using a hashmap.