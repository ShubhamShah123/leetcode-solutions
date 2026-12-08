"""
3. 242 Valid Anagram
https://leetcode.com/problems/242-valid-anagram/

Time:  O()
Space: O()
"""
from typing import List, Optional  # noqa: F401

class Solution:
    def solve(self, s: str, t: str):
        # Rename this method to match the LeetCode signature
        if not s or not t: return False
        if len(s) != len(t): return False
        
        freq = {}

        for char in s: 
            freq[char] = freq.get(char, 0) + 1
        
        for char in t:
            if char not in freq or freq[char] == 0:
                return False
            freq[char] -= 1
        
        return True


if __name__ == "__main__":
    s = Solution()

    test_cases = [
        ("anagram", "nagaram", True),
        ("rat", "car", False),
        ("a", "a", True),
        ("a", "b", False),
        ("ab", "ba", True),
        ("ab", "aa", False),
        ("aabb", "bbaa", True),
        ("aabb", "abab", True),
        ("aabbc", "abbcc", False),
        ("abcde", "edcba", True),
        ("aabbcc", "aabbcd", False),
        ("aaaaaa", "aaaaab", False),
        ("abcdefghijklmnopqrstuvwxyz", "zyxwvutsrqponmlkjihgfedcba", True),
        ("a" * 50000, "a" * 50000, True),
        ("a" * 49999 + "b", "a" * 49998 + "bb", False),
        ("café", "éfac", True),
        ("你好", "好你", True),
        ("नमस्ते", "तेनमस्", True),
        ("😀😂", "😂😀", True),
        ("€©★", "★€©", True),
        ("café", "caff", False),
        ("你好", "您好", False),
        ("😀😀😂", "😀😂😂", False),
        ("éé", "éa", False),
        ("こんにちは", "はこんにち", True),
        ("über", "reüb", True),
        ("mañana", "mañaan", True),
        ("αβγ", "γβα", True),
        ("αβγ", "αβδ", False),
        ("добро", "орбод", True),
        ("مرحبا", "ابحرم", True),
        ("👍❤️", "❤️👍", True),
        ("₹$€", "€₹$", True),
        ("🙂🙂", "🙂😂", False),
        ("é", "e\u0301", False)
    ]

    for i, (a, t, expected) in enumerate(test_cases, 1):
        result = s.solve(a, t)
        status = "PASS" if result == expected else "FAIL"
        print(f"Test {i}: {status} | got={result} expected={expected}")
        