# LeetCode 3598. Longest Common Prefix Between Adjacent Strings After Removals — Medium
# https://leetcode.com/problems/longest-common-prefix-between-adjacent-strings-after-removals/
# Submission 2207858994 — Accepted, Python3 (718/718)
#
# My thinking: removing words[i] deletes only the two adjacent
# pairs touching i and creates at most one new pair, (i-1, i+1),
# so every other pair survives. I precompute the LCP of each
# adjacent pair once, plus prefix and suffix maxima over those
# values. The answer for i is then the best surviving pair before
# i, the best surviving pair after i, or the LCP of the newly
# adjacent pair when both neighbours exist — whichever is largest.
# With two or fewer words no pair can remain, so the answer is 0.
# O(total length) time, O(n) space.
from typing import List


class Solution:
    def longestCommonPrefix(self, words: List[str]) -> List[int]:
        n = len(words)
        if n <= 2:
            return [0] * n

        def lcp(a: str, b: str) -> int:
            m = 0
            for x, y in zip(a, b):
                if x != y:
                    break
                m += 1
            return m

        pair = [lcp(words[i], words[i + 1]) for i in range(n - 1)]
        pref = [0] * (n - 1)  # pref[i] = max pair[0..i]
        suf = [0] * (n - 1)  # suf[i] = max pair[i..n-2]
        for i in range(n - 1):
            pref[i] = pair[i] if i == 0 else max(pref[i - 1], pair[i])
        for i in range(n - 2, -1, -1):
            suf[i] = pair[i] if i == n - 2 else max(suf[i + 1], pair[i])
        ans = []
        for i in range(n):
            best = 0
            if i - 2 >= 0:
                best = max(best, pref[i - 2])
            if i + 1 <= n - 2:
                best = max(best, suf[i + 1])
            if 0 < i < n - 1:
                best = max(best, lcp(words[i - 1], words[i + 1]))
            ans.append(best)
        return ans
