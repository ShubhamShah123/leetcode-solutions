# 7. 49 Group Anagrams

**Difficulty:** Medium | **Topic:** Array, Hash Map | **Link:** [LeetCode](https://leetcode.com/problems/group-anagrams/)

## Problem

Given an array of strings `strs`, group the anagrams together. Two strings are anagrams if they contain the same characters with the same frequencies, regardless of their order.

Return the grouped anagrams in any order.

**Constraints:**
- `1 <= strs.length <= 10^4`
- `0 <= strs[i].length <= 100`
- `strs[i]` consists of lowercase English letters.

## My Approach

1. **First thought (brute force):**
   - Compare each string with other strings to identify anagrams.
   - Group strings that contain the same characters with the same frequencies.
   - This would require repeated comparisons and checking character frequencies.

2. **Why it's not enough / what I noticed:**
   - Comparing every string against other strings introduces unnecessary repeated work.
   - Instead of comparing strings directly, I noticed that anagrams always have identical character frequencies.
   - Since the input contains only lowercase English letters, a fixed-size array of 26 elements can represent the frequency of each character.

3. **Optimized idea:**
   - Use a `defaultdict(list)` as a hash map.
   - For every string:
     - Create a frequency array of size 26 initialized with zeros.
     - Iterate through the string and increment the corresponding character's frequency using `ord(c) - ord('a')`.
     - Convert the frequency array into a tuple because lists are mutable and cannot be used as dictionary keys.
     - Use this tuple as the hash map key and append the original string to its corresponding group.
   - Return all grouped values using `list(hash_map.values())`.

## Complexity

Let:
- `N` = Number of strings.
- `K` = Maximum length of a string.
- 26 = Number of lowercase English letters.

- **Time:** O(N × K)
  - Each string requires O(K) to calculate character frequencies.
  - Tuple conversion and hash map operations take O(26) = O(1), assuming average-case hash map operations.
- **Space:** O(N)
  - The hash map stores the frequency-based keys and groups containing all N strings.
  - Each frequency key has a fixed size of 26.
  - Excluding the output, auxiliary space is O(N) for the stored keys.

## Edge Cases

- Empty string: `[""]` → `[[""]]`
- Single string: `["a"]` → `[["a"]]`
- All strings are anagrams: `["eat", "tea", "ate"]` → `[["eat", "tea", "ate"]]`
- No strings are anagrams: `["abc", "def"]` → `[["abc"], ["def"]]`
- Multiple groups of anagrams: `["eat", "tea", "tan", "ate", "nat", "bat"]`

## Takeaways

- **Hash Map + Frequency Counting:** Use character frequencies as a unique representation (signature) for grouping anagrams.
- **Immutable Dictionary Keys:** Python tuples can be used as dictionary keys, whereas lists cannot.
- **Fixed-Size Frequency Array:** When the character set is limited and known, frequency counting is more efficient than sorting.
- **Pattern:** Whenever multiple items need to be grouped based on shared characteristics, consider generating a normalized key or signature for each item.

