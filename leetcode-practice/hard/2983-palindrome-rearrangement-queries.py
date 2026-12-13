# LeetCode 2983. Palindrome Rearrangement Queries — Hard
# https://leetcode.com/problems/palindrome-rearrangement-queries/
# Submission 2211399402 — Accepted, Python3
#
# My thinking: a query can only fix the mismatched mirror
# pairs its two intervals cover, and the two intervals must
# hold the same multiset of letters outside the overlap.
# Prefix counts of bad pairs and of each letter answer both
# checks in O(1) per query.

from itertools import accumulate
from typing import List


class Solution:
    def canMakePalindromeQueries(self, s: str, queries: List[List[int]]) -> List[bool]:
        n = len(s)
        h = n // 2
        bad_pref = [0] * (h + 1)
        for i in range(h):
            bad_pref[i + 1] = bad_pref[i] + (s[i] != s[n - 1 - i])
        total_bad = bad_pref[h]
        cnt = [[0] * (n + 1) for _ in range(26)]
        for j, ch in enumerate(s):
            cnt[ord(ch) - 97][j + 1] = 1
        for c in range(26):
            cnt[c] = [0] + list(accumulate(cnt[c][1:]))
        res = []
        for a, b, c, d in queries:
            m1 = n - 1 - d
            m2 = n - 1 - c
            covered = bad_pref[b + 1] - bad_pref[a]
            covered += bad_pref[m2 + 1] - bad_pref[m1]
            x = a if a > m1 else m1
            y = b if b < m2 else m2
            if x <= y:
                covered -= bad_pref[y + 1] - bad_pref[x]
            if total_bad - covered > 0:
                res.append(False)
                continue
            left = [cnt[k][b + 1] - cnt[k][a] for k in range(26)]
            right = [cnt[k][d + 1] - cnt[k][c] for k in range(26)]
            p = a
            q = b if b < m1 - 1 else m1 - 1
            if p <= q:
                left = [l - (cnt[k][n - p] - cnt[k][n - 1 - q]) for k, l in enumerate(left)]
            p = a if a > m2 + 1 else m2 + 1
            q = b
            if p <= q:
                left = [l - (cnt[k][n - p] - cnt[k][n - 1 - q]) for k, l in enumerate(left)]
            p = m1
            q = m2 if m2 < a - 1 else a - 1
            if p <= q:
                right = [r - (cnt[k][q + 1] - cnt[k][p]) for k, r in enumerate(right)]
            p = m1 if m1 > b + 1 else b + 1
            q = m2
            if p <= q:
                right = [r - (cnt[k][q + 1] - cnt[k][p]) for k, r in enumerate(right)]
            ok = True
            for k in range(26):
                if left[k] != right[k] or left[k] < 0:
                    ok = False
                    break
            res.append(ok)
        return res
