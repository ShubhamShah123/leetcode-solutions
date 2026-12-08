# 3. 242 Valid Anagram

**Difficulty:** Easy | **Topic:** Array, Hash Map | **Link:** [LeetCode](https://leetcode.com/problems/valid-anagram/description/)

## Problem

Given two strings `s` and `t`, determine whether `t` is an anagram of `s`.

Two strings are anagrams if they contain exactly the same characters with the same frequencies, regardless of their order.

Return `True` if they are anagrams; otherwise, return `False`.

**Constraints:**
- `1 <= s.length, t.length <= 5 * 10^4`
- `s` and `t` consist of only lowercase English letters.

## My Approach

1. **First thought (brute force):**
   - Sort both strings alphabetically.
   - Compare the sorted strings.
   - If both sorted strings are identical, they are anagrams; otherwise, they are not.
   - Time complexity: O(n log n).

2. **Why it's not enough / what I noticed:**
   - Sorting requires O(n log n) time.
   - Since the strings contain only lowercase English letters, there are only 26 possible characters.
   - Instead of sorting, I can track the frequency of each character using a fixed-size array.
   - This allows me to solve the problem in linear time.

3. **Optimized idea:**
   - First, check whether both strings have the same length. If not, return `False`.
   - Create an array of 26 zeros to track character frequencies.
   - Traverse both strings simultaneously:
     - Increment the frequency for each character in `s`.
     - Decrement the frequency for each character in `t`.
   - After the traversal, check whether every element in the frequency array is zero.
   - If all frequencies are zero, return `True`; otherwise, return `False`.

## Complexity

- **Time:** O(n) — One traversal of both strings and one traversal of the fixed-size 26-element array.
- **Space:** O(1) — The frequency array always contains exactly 26 elements, regardless of input size.

## Edge Cases

- Different string lengths: `"ab"` and `"abc"` → `False`.
- Same characters in different orders: `"anagram"` and `"nagaram"` → `True`.
- Same length but different character frequencies: `"ab"` and `"aa"` → `False`.
- Repeated characters: `"aabb"` and `"bbaa"` → `True`.
- Completely different characters: `"rat"` and `"car"` → `False`.

## Takeaways

- Anagrams depend on character frequencies, not character positions.
- A frequency array is an efficient alternative to sorting when the character set is fixed and known.
- Incrementing and decrementing frequencies allows both strings to be processed in a single traversal.
- Checking `sum(array) == 0` is not sufficient because positive and negative frequencies can cancel each other out.
- Use `all(x == 0 for x in array)` to verify that every character frequency balances.
- When the character set is fixed (26 lowercase English letters), a fixed-size array provides O(1) auxiliary space.
- For arbitrary Unicode characters, use a dictionary or `Counter` instead of a 26-element array.

