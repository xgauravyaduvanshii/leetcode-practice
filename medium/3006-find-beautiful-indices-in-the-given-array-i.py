# LeetCode 3006. Find Beautiful Indices in the Given Array I — Medium
# https://leetcode.com/problems/find-beautiful-indices-in-the-given-array-i/
# Submission 2206293499 — Accepted, Python3
#
# My thinking: an index is beautiful when the string a starts there
# and some occurrence of b starts within k positions of it. I list
# every start of a and every start of b (both lists come out
# sorted), then for each a-start I binary-search the b-starts for
# the first one at or after i - k and check whether it is still at
# most i + k away.

from typing import List


class Solution:
    def beautifulIndices(self, s: str, a: str, b: str, k: int) -> List[int]:
        import bisect
        A = [i for i in range(len(s) - len(a) + 1) if s[i:i + len(a)] == a]
        B = [j for j in range(len(s) - len(b) + 1) if s[j:j + len(b)] == b]
        return [i for i in A if (lambda p: p < len(B) and B[p] <= i + k)(bisect.bisect_left(B, i - k))]
