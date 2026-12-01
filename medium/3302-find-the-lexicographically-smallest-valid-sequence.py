# LeetCode 3302. Find the Lexicographically Smallest Valid Sequence — Medium
# https://leetcode.com/problems/find-the-lexicographically-smallest-valid-sequence/
# Submission 2207089994 — Accepted, Python3

# My thinking:
# I first match word2 into word1 from the right, which gives, for every
# suffix of word2, the latest index it can start at — so a suffix is
# exactly matchable from i exactly when that index is at least i. While
# scanning word1 from the left I take every exact match I meet: taking
# the smallest available index can never hurt, because any valid
# completion from here still works after taking it. A mismatch can only
# be taken as the one allowed change when the rest of word2 still
# matches exactly afterwards; otherwise I skip the character. That
# greedy choice gives the lexicographically smallest index array.

from typing import List


class Solution:
    def validSequence(self, word1: str, word2: str) -> List[int]:
        n, m = len(word1), len(word2)
        # pos[i] = start of the latest exact match of word2[i:] in word1
        # (-1 when it cannot be matched exactly); pos[m] = n.
        pos = [-1] * (m + 1)
        pos[m] = n
        p = n - 1
        for i in range(m - 1, -1, -1):
            while p >= 0 and word1[p] != word2[i]:
                p -= 1
            if p < 0:
                break
            pos[i] = p
            p -= 1

        ans: List[int] = []
        i = 0
        j = 0
        used = False
        while j < m and i < n:
            if word1[i] == word2[j]:
                # Always take an exact match: it is the smallest index
                # this position can take, and the rest stays matchable.
                ans.append(i)
                j += 1
                i += 1
            elif not used and pos[j + 1] >= i + 1:
                # Spend the one change here; the rest must then match
                # exactly, which pos[j + 1] >= i + 1 guarantees.
                ans.append(i)
                used = True
                j += 1
                i += 1
            else:
                i += 1
        return ans if j == m else []
