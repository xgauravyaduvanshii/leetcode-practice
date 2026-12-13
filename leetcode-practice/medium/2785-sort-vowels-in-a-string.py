# LeetCode 2785. Sort Vowels in a String — Medium
# https://leetcode.com/problems/sort-vowels-in-a-string/
# Submission 2205279085 — Accepted, Python3
#
# My thinking: collect the vowels in order, sort them by
# ASCII value (uppercase letters sort before lowercase), and
# write them back into the vowel positions, leaving every
# consonant exactly where it was.
class Solution:
    def sortVowels(self, s: str) -> str:
        vowels = set("aeiouAEIOU")
        chars = list(s)
        vs = sorted(c for c in chars if c in vowels)
        it = iter(vs)
        for i, c in enumerate(chars):
            if c in vowels:
                chars[i] = next(it)
        return "".join(chars)
