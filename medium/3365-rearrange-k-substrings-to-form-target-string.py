# LeetCode 3365. Rearrange K Substrings to Form Target String — Medium
# https://leetcode.com/problems/rearrange-k-substrings-to-form-target-string/
# Submission 2207245974 — Accepted, Python3

# My thinking:
# Splitting s into k equal pieces is forced: every piece has length
# n / k, so the only freedom is the order the pieces end up in. That
# means t is reachable exactly when its pieces are the same multiset
# as s's pieces — same pieces, same counts, in any order. I cut both
# strings into their k chunks and compare the two multisets.

from collections import Counter


class Solution:
    def isPossibleToRearrange(self, s: str, t: str, k: int) -> bool:
        m = len(s) // k
        s_chunks = Counter(s[i:i + m] for i in range(0, len(s), m))
        t_chunks = Counter(t[i:i + m] for i in range(0, len(t), m))
        return s_chunks == t_chunks
