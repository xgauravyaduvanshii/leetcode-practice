# LeetCode 3913. Sort Vowels by Frequency — Medium
# https://leetcode.com/problems/sort-vowels-by-frequency/
# Submission 2208893383 — Accepted, Python3 (999/999 testcases)
#
# My thinking: only the vowels move — every consonant stays exactly
# where it is. I count how often each vowel appears and note where
# each vowel first shows up, then order the vowels by decreasing
# frequency, breaking ties by first occurrence. I lay those vowels
# out in that order (each one repeated as many times as it occurs)
# and write them back into the vowel slots from left to right, so
# the most frequent vowel fills the earliest vowel slots. Counting
# and sorting five vowels is O(n) time.
class Solution:
    def sortVowels(self, s: str) -> str:
        vowels = set("aeiou")
        freq = {}
        first = {}
        for i, ch in enumerate(s):
            if ch in vowels:
                freq[ch] = freq.get(ch, 0) + 1
                if ch not in first:
                    first[ch] = i
        order = sorted(freq, key=lambda v: (-freq[v], first[v]))
        pool = []
        for v in order:
            pool.extend([v] * freq[v])
        res = list(s)
        j = 0
        for i, ch in enumerate(res):
            if ch in vowels:
                res[i] = pool[j]
                j += 1
        return "".join(res)
