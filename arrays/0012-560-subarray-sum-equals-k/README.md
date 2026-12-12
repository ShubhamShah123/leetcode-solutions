# 12. 560 Subarray Sum Equals K

**Difficulty:** Medium | **Topic:** Array, Prefix Sum, Hash Map | **Link:** [LeetCode](https://leetcode.com/problems/subarray-sum-equals-k/)

## Problem
Given an integer array `nums` and an integer `k`, return the total number of continuous subarrays whose elements add up to `k`.

**Constraints:**
- `1 <= nums.length <= 2 * 10^4`
- `-1000 <= nums[i] <= 1000`
- `-10^7 <= k <= 10^7`

## My Approach

1. **First thought (brute force):**
   - Generate every possible contiguous subarray.
   - Calculate the sum of each subarray and check whether it equals `k`.
   - Increment the count whenever a matching subarray is found.
   - This takes O(N²) time if the running sum is maintained while extending each subarray.

2. **Why it's not enough / what I noticed:**
   - Recalculating or maintaining sums for every possible subarray is inefficient.
   - Prefix sums allow us to calculate subarray sums using the difference between two prefix sums.
   - A hashmap can store the frequency of previously encountered prefix sums, avoiding the need to search through all previous positions.
   - A sliding window is not generally suitable because the array can contain negative numbers, so the window sum is not guaranteed to change monotonically.

3. **Optimized idea — Prefix Sum + Hash Map:**
   - Maintain a running `prefix_sum` while traversing the array.
   - Use a hashmap to store the frequency of each prefix sum encountered.
   - Initialize the hashmap with `{0: 1}` to account for subarrays starting at index `0`.
   - For every element:
     1. Add the current element to `prefix_sum`.
     2. Calculate `temp = prefix_sum - k`.
     3. If `temp` exists in the hashmap, add its frequency to `count`.
     4. Update the hashmap with the frequency of the current `prefix_sum`.
   - Return `count`.

   **Key formula:**

   `current_prefix_sum - previous_prefix_sum = k`

   Rearranging:

   `previous_prefix_sum = current_prefix_sum - k`

   The hashmap tells us how many previous prefix sums satisfy this condition.

## Complexity
- **Time:** O(N) — Traverse the array once. Hashmap lookups and updates take O(1) average time.
- **Space:** O(N) — The hashmap can store up to N + 1 distinct prefix sums.

## Edge Cases
- **Single-element match:** `[5]`, `k = 5` → `1`
- **No matching subarray:** `[1, 2, 3]`, `k = 10` → `0`
- **Multiple zeros:** `[0, 0, 0]`, `k = 0` → `6`
- **Negative numbers:** `[-1, -1, 1]`, `k = -1` → `3`
- **Mixed positive and negative numbers:** `[1, -1, 0]`, `k = 0` → `3`
- **Repeated prefix sums:** `[1, -1, 1, -1]`, `k = 0` → `4`

## Takeaways
- Prefix sums help calculate the sum of any contiguous subarray using the difference between two prefix sums.
- A hashmap storing prefix-sum frequencies makes it possible to count matching subarrays in O(1) average lookup time.
- Initialize the hashmap with `{0: 1}` to handle subarrays that begin at index `0`.
- Add the frequency of the required previous prefix sum, not just `1`, because multiple previous prefix sums may produce valid subarrays.
- Check for the required previous prefix sum before updating the hashmap with the current prefix sum.
- Sliding window is not generally reliable for this problem because negative numbers are allowed.
- This problem demonstrates the **Prefix Sum + Hash Map Frequency** pattern.