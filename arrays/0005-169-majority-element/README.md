# 5. 169 Majority Element

**Difficulty:** Easy | **Topic:** Array, Hash Map, Boyer-Moore Voting Algorithm | **Link:** [LeetCode](https://leetcode.com/problems/majority-element/description/)

## Problem
We have to find the number in the array which is the *majority element*. Any number that appears more than half the length of the input array (`n // 2`) times is termed the *Majority Element*.

**Constraints:**
- `1 <= n <= 5 * 10^4`
- `-10^9 <= nums[i] <= 10^9`
- A majority element is guaranteed to exist.

## My Approach
1. **First thought (Hash Map):**
   - Traverse the input list and maintain a Hash Map with the frequency of each element.
   - Traverse the Hash Map again and find the element whose frequency is greater than `n // 2`.
   - Return that element.

2. **Why it's not enough / what I noticed:**
   - The solution takes O(N) time and O(N) space.
   - Since the problem can be solved in linear time, I looked for a way to reduce the auxiliary space to O(1).

3. **Optimized idea (Boyer-Moore Voting Algorithm):**
   - The majority element appears more times than all the other elements combined.
   - If we pair and eliminate two different elements, the majority element cannot be completely eliminated.
   - Maintain two variables:
     - `candidate`: The current potential majority element.
     - `count`: The number of votes for the candidate.
   - If `count == 0`, select the current element as the new candidate.
   - If the current element equals the candidate, increment `count`.
   - Otherwise, decrement `count`.
   - At the end, the candidate will be the majority element.

## Complexity
- **Time:** O(N) – Traverse the array once.
- **Space:** O(1) – Only two variables are maintained, regardless of input size.

## Edge Cases
- Array containing only one element: `[5]`
- All elements are identical: `[2, 2, 2, 2]`
- Majority element is negative: `[-1, -1, 2, -1, 3]`
- Majority element is zero: `[0, 1, 0, 0, 2]`
- Majority element appears exactly `n // 2 + 1` times: `[1, 2, 1, 2, 1]`
- Majority element appears at the end of the array: `[1, 2, 3, 3, 3]`
- Large positive and negative integer values.

## Takeaways
- Learned the Boyer-Moore Voting Algorithm for finding the majority element in O(N) time and O(1) space.
- A majority element appears more times than all the other elements combined.
- Pairwise cancellation of different elements cannot eliminate the majority element completely.
- Learned to look for mathematical properties in a problem to optimize space complexity instead of always relying on additional data structures.
- A Hash Map solution can be optimal in time complexity but not necessarily in space complexity.