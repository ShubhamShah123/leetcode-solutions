# 1. Two Sum

**Difficulty:** Easy | **Topic:** Array, Hash Map | **Link:** [LeetCode](https://leetcode.com/problems/two-sum/)

## Problem
<!-- Paraphrase the statement and list the constraints. -->
You are given an array of integers `nums` and an integer `target`, return *indices of the two numbers such that they add up to* `target`.

You may assume that each input would have *exactly one solution*, and you may not use the **same** element twice.

You can return the answer in any order.

**Constraints:**

- 2 <= nums.length <= 104
- -10<sup>9</sup> <= nums[i] <= 10<sup>9</sup>
- -10<sup>9</sup> <= target <= 10<sup>9</sup>

## My Approach
1. **First thought (brute force):**
- The brute force checks every element and the next element and compares it with the target. 
- This results in nested for-loops and increase in complexity to O(N<sup>2</sup>)
2. **Optimized idea:**
- Using the hashmap.
- Run the loop from start of array to end:
    - Take the difference of the target and the num.
    - if the difference is in the hashmap, return the value of that difference in map and the index of current num.
    - if the difference is not in the hashmap, add the num with it's index in the hashmap.

## Complexity
- **Time:** O(N)
- **Space:** O(N)

## Edge Cases
- Duplicated Numbers
- Negative Numbers (Covered in this code)

