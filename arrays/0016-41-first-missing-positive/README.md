
# 16. 41 First Missing Positive

**Difficulty:** Hard | **Topic:** Array, Hash Map, In-place Array Manipulation

## Problem

Given an unsorted integer array `nums`, return the smallest positive integer (greater than zero) that is not present in the array.

**Constraints:**
- `1 <= len(nums) <= 10^5`
- `-2^31 <= nums[i] <= 2^31 - 1`
- Time complexity must be O(n).
- Auxiliary space complexity must be O(1).

## My Approach

### 1. First thought (brute force): Boolean Array

- Create a boolean array of size `n + 2`, initialized to `False`.
- Iterate through `nums` and mark the corresponding index as `True` for every positive number within `[1, n]`.
- Ignore negative numbers, zero, and numbers greater than `n`.
- Iterate from `1` to `n + 1` and return the first number whose corresponding boolean index is `False`.

**Example:**

```python
nums = [3, 4, -1, 1]
```

Boolean array:

```text
Index:  0  1  2  3  4  5
Value:  F  T  F  T  T  F
```

The first missing positive integer is `2`.

**Complexity:**
- Time: O(n) — One traversal to mark numbers and another to find the missing number.
- Space: O(n) — Additional boolean array of size `n + 2`.

### 2. Why it's not enough / what I noticed

- The boolean array approach achieves O(n) time but requires O(n) additional space.
- The problem requires O(1) auxiliary space.
- For an array of length `n`, the smallest missing positive integer must be within `[1, n + 1]`.
- Therefore, we only need to track numbers from `1` through `n`.
- Instead of creating another array, we can use the input array itself to mark the presence of numbers.

### 3. Optimized idea: In-place Index Marking

**Step 1: Normalize the array**

- Check whether the array contains `1`. If not, return `1`.
- Replace all numbers less than or equal to `0` or greater than `n` with `1`.
- This ensures that all values are within the valid range `[1, n]`.

Example:

```python
nums = [3, 4, -1, 1]
# After normalization:
[3, 4, 1, 1]
```

**Step 2: Mark the presence of numbers using negative signs**

- Iterate through the array.
- Take the absolute value of the current number because previous iterations might have made it negative.
- Map the number to its corresponding index using `num - 1`.
- Make the value at that index negative to indicate that the number exists.

```python
num = abs(nums[i])
idx = num - 1
nums[idx] *= -1
```

Example:

```python
# Before marking
[3, 4, 1, 1]

# After marking
[-3, 4, -1, -1]
```

A negative value at an index means the corresponding positive integer exists.

**Step 3: Find the first positive value**

- Traverse the array again.
- The first positive value indicates that its corresponding index + 1 is missing.
- If every element is negative, return `n + 1`.

```python
for i in range(n):
    if nums[i] > 0:
        return i + 1

return n + 1
```

## Complexity

**Approach 1: Boolean Array**
- Time: O(n)
- Space: O(n)

**Approach 2: In-place Index Marking**
- Time: O(n)
  - Normalization: O(n)
  - Index marking: O(n)
  - Finding the missing number: O(n)
- Space: O(1) — Uses the input array for marking and only a constant number of additional variables.

## Edge Cases

- Single element: `[1] -> 2`, `[2] -> 1`.
- All negative or zero: `[-3, -2, 0] -> 1`.
- Consecutive positive numbers: `[1, 2, 3, 4] -> 5`.
- Duplicates: `[1, 1, 2, 2] -> 3`.
- Numbers greater than n: `[7, 8, 9, 11, 12] -> 1`.
- Missing 1: `[2, 3, 4] -> 1`.
- Mixed values: `[3, 4, -1, 1] -> 2`.

## Takeaways

- **Bounded search space:** For an array of length `n`, the answer must be between `1` and `n + 1`.
- **In-place marking:** Use the input array itself as an auxiliary data structure by modifying element signs.
- **Index mapping:** Map a number `x` to index `x - 1` to track its presence.
- **Normalization:** Replace invalid values (negative numbers, zero, and numbers greater than `n`) with `1` to prevent invalid index access.
- **Space optimization:** Sometimes the input array can serve as its own data structure, eliminating the need for additional memory.
- **Python detail:** Use `abs(nums[i])` during marking because previous iterations may have already made elements negative.
