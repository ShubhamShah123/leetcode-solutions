# 9. 238 Product of Array Except Self

**Difficulty:** Medium | **Topic:** Array, Prefix Product, Suffix Product | **Link:** [LeetCode](https://leetcode.com/problems/product-of-array-except-self/)

## Problem
Given an integer array `nums`, return an array `answer` where `answer[i]` is the product of every element in `nums` except `nums[i]`.

**Constraints:**
- `2 <= nums.length <= 10^5`
- `-30 <= nums[i] <= 30`
- The product of any prefix or suffix of `nums` is guaranteed to fit in a 32-bit integer.
- Division is not allowed.
- The solution must run in O(N) time.

## My Approach

1. **First thought (brute force):**
   - For each index, iterate through the array and multiply every element except the current element.
   - This requires O(N²) time because the array is traversed for every position.

2. **Why it's not enough / what I noticed:**
   - Repeatedly calculating products is inefficient.
   - The product excluding the current element can be divided into two parts:
     - Product of all elements to its left (prefix).
     - Product of all elements to its right (suffix).
   - This avoids division and naturally handles zeros and negative numbers.

3. **Optimized idea — Prefix and Suffix Arrays:**
   - Create a `prefix` array where `prefix[i]` stores the product of all elements before index `i`.
   - Create a `suffix` array where `suffix[i]` stores the product of all elements after index `i`.
   - Initialize `prefix[0]` and `suffix[n]` to `1`, representing an empty product.
   - Calculate each answer using `answer[i] = prefix[i] * suffix[i+1]`.
   - This approach takes O(N) time and O(N) auxiliary space.

4. **Further optimization — O(1) Auxiliary Space:**
   - Instead of maintaining separate prefix and suffix arrays, reuse the output array to store prefix products.
   - Initialize `ans` with `1` for every position.
   - Traverse from left to right and store the prefix product at each index.
   - Traverse from right to left using a single variable `suffix`, initially set to `1`.
   - At each index:
     - Multiply `ans[i]` by the current suffix product.
     - Update `suffix` by multiplying it with `nums[i]`.
   - This eliminates the need for separate prefix and suffix arrays.

## Complexity

**Prefix and Suffix Arrays:**
- **Time:** O(N) — Three traversals to build prefix, build suffix, and calculate the answer.
- **Space:** O(N) — Separate prefix and suffix arrays, excluding the output array.

**Optimized Approach:**
- **Time:** O(N) — Two traversals: one for prefix products and one for suffix products.
- **Auxiliary Space:** O(1) — Only a single variable (`suffix`) is used in addition to the output array. The output array itself is excluded.

## Edge Cases
- **Minimum array length:** `[2, 3]` → `[3, 2]`
- **Single zero:** `[1, 2, 0, 4]` → `[0, 0, 8, 0]`
- **Multiple zeros:** `[0, 0, 1, 2]` → `[0, 0, 0, 0]`
- **Negative numbers:** `[-1, -2, -3, -4]` → `[-24, -12, -8, -6]`
- **Mixed positive and negative numbers:** `[-2, -1, 0, 1, 2]` → `[0, 0, 4, 0, 0]`
- **Repeated elements:** `[2, 2, 2, 2]` → `[8, 8, 8, 8]`

## Takeaways
- Prefix and suffix products help solve problems where each output depends on all elements except the current one.
- An empty product is `1`, which simplifies boundary handling.
- The output array can sometimes be reused to store intermediate calculations.
- A running variable can replace an entire auxiliary array when traversing in reverse.
- Always distinguish between total space complexity and auxiliary space complexity when the output array is excluded.
- This problem demonstrates how an O(N) solution can also achieve O(1) auxiliary space without using division.