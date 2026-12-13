# LeetCode 3543. Maximum Weighted K-Edge Path — Medium
# https://leetcode.com/problems/maximum-weighted-k-edge-path/
# Submission 2207696979 — Accepted, Python3 (959/959)
#
# My thinking: only sums below t can ever be the answer, and t is
# at most 600, so I keep the reachable sums for each node as a
# bitmask — bit s set means some path of the current length ends
# here with total s. A path may start at any node, so every node
# starts with just bit 0 set. Each of the k steps shifts every
# node's mask along each outgoing edge by the edge weight and masks
# off anything reaching t or more, OR-ing the results into the next
# layer. After k steps the answer is the highest set bit anywhere,
# or -1 when nothing is reachable.
from typing import List


class Solution:
    def maxWeight(self, n: int, edges: List[List[int]], k: int, t: int) -> int:
        mask = (1 << t) - 1
        dp = [1] * n
        for _ in range(k):
            ndp = [0] * n
            for u, v, w in edges:
                ndp[v] |= (dp[u] << w) & mask
            dp = ndp
        best = -1
        for bits in dp:
            if bits:
                best = max(best, bits.bit_length() - 1)
        return best
