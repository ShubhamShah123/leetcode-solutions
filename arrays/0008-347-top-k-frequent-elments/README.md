# 8. 347 Top K Frequent Elements

**Difficulty:** Medium | **Topic:** Array, Hash Map, Heap, Bucket Sort | **Link:** [LeetCode](https://leetcode.com/problems/top-k-frequent-elements/)

## Problem

Given an integer array `nums` and an integer `k`, return the `k` most frequent elements.

The output can be returned in any order.

**Constraints:**
- `1 <= nums.length <= 10^5`
- `-10^4 <= nums[i] <= 10^4`
- `k` is in the range `[1, number of unique elements in nums]`.
- The answer is guaranteed to be unique.

## My Approach

### Approach 1: Hash Map + Min-Heap

1. **First thought (brute force):**
   - Count the frequency of each element using a hash map.
   - Sort the elements by their frequencies in descending order.
   - Return the first `k` elements.
   - Time complexity: O(N + M log M).

2. **Why it's not enough / what I noticed:**
   - Sorting all unique elements is unnecessary when we only need the top `k`.
   - Instead of sorting everything, we can maintain a min-heap of size `k`.
   - The heap keeps track of the `k` most frequent elements seen so far.

3. **Optimized idea:**
   - Build a frequency hash map using `element → frequency`.
   - Create a min-heap that stores `[frequency, element]`.
   - Iterate through the frequency map:
     - If the heap contains fewer than `k` elements, insert the current element.
     - If the heap is full, compare the current frequency with the smallest frequency in the heap.
     - If the current frequency is greater, remove the smallest element and insert the current one.
   - Return the elements stored in the heap.

### Approach 2: Hash Map + Bucket Sort

1. **First thought:**
   - The maximum possible frequency of an element is `N` (the length of the input array).
   - Therefore, frequency can be used directly as an index in an array.

2. **Why it's better:**
   - We don't need to sort elements or maintain a heap.
   - Elements with the same frequency can be stored in the same bucket.
   - We can traverse the buckets from highest frequency to lowest frequency.

3. **Optimized idea:**
   - Build a frequency hash map using `element → frequency`.
   - Create a bucket array of size `N + 1`, where the index represents frequency.
   - Iterate through the frequency map and place each element into its corresponding frequency bucket.
   - Traverse the bucket array backwards, starting from the highest frequency.
   - Append elements to the result until `k` elements have been collected.
   - Return the result.

## Complexity

Let:
- `N` = Total number of elements in the input array.
- `M` = Number of unique elements.
- `K` = Number of top frequent elements required.

### Approach 1: Hash Map + Min-Heap

- **Time:** O(N + M log K)
  - Building the frequency map: O(N).
  - Inserting/removing elements from a heap of size K: O(log K) per operation, across M unique elements.
  - Extracting results: O(K).
- **Space:** O(M + K) = O(M)
  - Frequency hash map: O(M).
  - Min-heap: O(K).

### Approach 2: Hash Map + Bucket Sort

- **Time:** O(N)
  - Building the frequency map: O(N).
  - Initializing N + 1 buckets: O(N).
  - Populating buckets: O(M).
  - Traversing buckets: O(N).
- **Space:** O(N)
  - Frequency hash map: O(M).
  - Bucket array: O(N).
  - Result: O(K).

## Edge Cases

- Single element: `nums = [1], k = 1` → `[1]`
- All elements have the same frequency: `nums = [1, 2, 3, 4], k = 2` → Any two elements.
- One element has a significantly higher frequency: `nums = [5, 5, 5, 5, 1, 2, 3], k = 1` → `[5]`
- Negative numbers: `nums = [-1, -1, -1, 2, 2, 3], k = 2` → `[-1, 2]`
- K equals the number of unique elements: `nums = [1, 1, 2, 2, 3, 3], k = 3` → `[1, 2, 3]`
- Multiple elements share the same frequency, but the answer remains unique: `nums = [1, 1, 2, 2, 3, 4, 4, 4], k = 2` → `[4, 1]`

## Takeaways

- **Frequency Counting:** Hash maps are useful for tracking the occurrence of elements.
- **Min-Heap of Size K:** When only the top K elements are needed, maintaining a heap of size K avoids sorting all unique elements.
- **Bucket Sort:** When values fall within a known frequency range, frequency can be used as an index to group elements.
- **Frequency-Based Grouping:** Multiple elements can be stored in the same bucket when they share the same frequency.
- **Optimization:** Bucket Sort improves the time complexity from O(N + M log K) to O(N), at the cost of additional space.
- **Pattern:** Hash Map + Heap for Top K problems; Hash Map + Bucket Sort when the frequency range is bounded and direct frequency indexing is possible.