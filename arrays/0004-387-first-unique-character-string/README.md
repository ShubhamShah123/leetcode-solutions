# 4. 387 First Unique Character in a String

**Difficulty:** Easy | **Topic:** Array, Hash Map | **Link:** [LeetCode](https://leetcode.com/problems/first-unique-character-in-a-string/)

## Problem

Given a string `s`, find the index of the first character that appears exactly once in the string. If no such character exists, return `-1`.

**Constraints:**
- `1 <= s.length <= 10^5`
- `s` consists of only lowercase English letters.

## My Approach

1. **First thought (brute force):**
   - Iterate through each character in the string.
   - For every character, count how many times it appears in the entire string.
   - If its frequency is exactly 1, return its index.
   - If no unique character is found, return `-1`.
   - Time complexity: O(n²).

2. **Why it's not enough / what I noticed:**
   - Counting the frequency of each character repeatedly is inefficient.
   - The same character frequencies are recalculated multiple times.
   - Instead, I can use a Hash Map to store the frequency of each character.
   - This allows me to calculate frequencies once and reuse them.

3. **Optimized idea:**
   - First traversal: Build a Hash Map containing each character and its frequency.
   - Second traversal: Iterate through the hashmap.
   - As soon as we encounter the count 1, return its index immediately when found.
   - If no unique character exists, return `-1`.

## Complexity

- **Time:** O(n) — Two traversals of the string, each taking O(n).
- **Space:** O(1) — Since the string contains only lowercase English letters, the Hash Map can contain at most 26 distinct characters.

## Edge Cases

- String contains only one character: `"a"` → `0`.
- No unique characters: `"aabb"` → `-1`.
- First unique character appears at the end: `"aabbc"` → `4`.
- Multiple unique characters: `"leetcode"` → `0` (return the first one).
- All characters are unique: `"abcde"` → `0`.

## Takeaways

- Hash Maps are useful for storing character frequencies efficiently.
- Instead of repeatedly counting occurrences, calculate frequencies once and reuse them.
- A two-pass approach is effective for frequency-based string problems:
  1. First pass: Count frequencies.
  2. Second pass: Find the first character satisfying the condition.
- When a problem asks for the **first occurrence**, traverse the original string in order rather than relying on the order of frequency values.
- A fixed alphabet of 26 lowercase English letters means auxiliary space is O(1).