"""
4. 387 First Unique Character String
https://leetcode.com/problems/387-first-unique-character-string/

Time:  O()
Space: O()
"""
from typing import List, Optional  # noqa: F401


class Solution:
    def solve(self, s: str) -> int:
        hashMap = {}
        for i, char in enumerate(s):
            if char in hashMap:
                v_ind, v_cnt = hashMap[char] # v = (index, count)
                hashMap[char] = [v_ind, v_cnt + 1]
            else:
                hashMap[char] = [i, 1]
        for _, v in hashMap.items():
            if v[1] == 1:
                return v[0]                
        return -1


if __name__ == "__main__":
    s = Solution()

    # (input, expected) pairs, include edge cases
    tests = [
        ("leetcode", 0),
        ("loveleetcode", 2),
        ("aabb", -1),
        ("a", 0),
        ("aa", -1),
        ("ab", 0),
        ("ba", 0),
        ("aab", 2),
        ("abb", 0),
        ("abcabc", -1),
        ("aabbc", 4),
        ("aabbcc", -1),
        ("abcdabcdx", 8),
        ("abcde", 0),
        ("aabbccddeef", 10),
        ("zzzzx", 4),
        ("aabccde", 2),
        ("abacabad", 1),
        ("abcdefghijklmnopqrstuvwxyz", 0),
        ("a" * 100000, -1),
        ("a" * 99999 + "b", 99999),
        ("a" * 50000 + "b" + "a" * 49999, 50000),
        ("a" * 50000 + "b" * 50000, -1),
        ("a" * 49999 + "bc" + "a" * 49999, 49999),
        ("abcdefghijklmnopqrstuvwxyz" * 3846 + "z", -1)
    ]

    for i, (args, expected) in enumerate(tests, 1):
        result = s.solve(args)
        status = "PASS" if result == expected else "FAIL"
        print(f"Test {i}: {status} | got={result} expected={expected}")
