# LeetCode 3517. Smallest Palindromic Rearrangement I — Medium
# https://leetcode.com/problems/smallest-palindromic-rearrangement-i/
# Submission 2207560478 — Accepted, Python3 (930/930)
#
# My thinking: s is guaranteed palindromic, so at most one character
# has an odd count. The smallest palindromic rearrangement puts the
# lexicographically smallest half first: take half of each character's
# count, in sorted order, as the left half; the odd-count character
# (if any) sits in the middle; the right half is the left half
# reversed. Any other palindrome would have a larger character
# earlier in its first half.
from collections import Counter


class Solution:
    def smallestPalindrome(self, s: str) -> str:
        cnt = Counter(s)
        half = []
        mid = ''
        for ch in sorted(cnt):
            half.append(ch * (cnt[ch] // 2))
            if cnt[ch] % 2:
                mid = ch
        h = ''.join(half)
        return h + mid + h[::-1]
