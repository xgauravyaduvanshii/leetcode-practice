# LeetCode 3472. Longest Palindromic Subsequence After at Most K Operations — Medium
# https://leetcode.com/problems/longest-palindromic-subsequence-after-at-most-k-operations/
# Submission 2207446656 — Accepted, Python3

# My thinking:
# Changing a character costs the circular alphabet distance: two
# letters a apart on the 26-cycle can be made equal for min(a, 26-a)
# operations, by moving both towards a meeting letter. A palindrome is
# built from the outside in, so instead of tracking the operation
# budget directly I track, for every interval, the cheapest cost of
# each possible palindrome length inside it: cost[l][r][m] is the
# minimum operations needed for a palindromic subsequence of length m
# in s[l..r]. Skipping an end never hurts, so the cost is the min of
# the two one-shorter intervals; or I use both ends as a pair, paying
# their circular distance plus the cheapest palindrome of length m-2
# inside. A single character costs 0, and an empty interval costs 0
# for length 0. I only need the last two interval lengths at a time,
# so I roll the layers. The answer is the largest m whose cheapest
# cost over the whole string is within k.


class Solution:
    def longestPalindromicSubsequence(self, s: str, k: int) -> int:
        n = len(s)
        INF = 10 ** 9
        # Length-0 intervals: only length 0 is possible, for free.
        prev2 = [[0] for _ in range(n + 1)]
        # Length-1 intervals: length 0 or 1, both free.
        prev1 = [[0, 0] for _ in range(n)]
        for length in range(2, n + 1):
            cur = [None] * (n - length + 1)
            for l in range(n - length + 1):
                r = l + length - 1
                diff = abs(ord(s[l]) - ord(s[r]))
                d = diff if diff <= 13 else 26 - diff
                A = prev1[l + 1]  # cost inside s[l+1..r]
                B = prev1[l]      # cost inside s[l..r-1]
                C = prev2[l + 1]  # cost inside s[l+1..r-1]
                # Pad to length+1 so every index is safe; padded
                # entries are INF, meaning "that length is impossible".
                Ap = A + [INF] * (length + 1 - len(A))
                Bp = B + [INF] * (length + 1 - len(B))
                # Cp[m] is the cost of pairing the ends plus a
                # length-(m-2) palindrome inside: C[m-2] + d.
                Cp = [INF, INF] + [c + d for c in C]
                cur[l] = [0, 0] + [
                    min(a, b, c)
                    for a, b, c in zip(Ap[2:], Bp[2:], Cp[2:])
                ]
            prev2, prev1 = prev1, cur
        final = prev1[0]
        return max(m for m, cost in enumerate(final) if cost <= k)
