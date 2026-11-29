# LeetCode 2896. Apply Operations to Make Two Strings Equal — Medium
# https://leetcode.com/problems/apply-operations-to-make-two-strings-equal/
# Submission 2205983049 — Accepted, Python3
#
# My thinking: only the positions where the strings differ matter.
# An odd number of differences can never be fixed, and each pair
# of differences costs min(x, distance) — flip both directly for x,
# or walk adjacent flips for the distance. The cheapest pairing can
# nest (for example differences [0, 50, 51, 100] with x = 10 costs
# 11 by pairing 0 with 100 and 50 with 51), so a plain adjacent-pair
# pass is not enough. I walk the differences left to right, keeping
# how many are still unmatched and whether the last one is still
# open to pair with the next at the distance price; unmatched ones
# left over at the end pair up at x each.
class Solution:
    def minOperations(self, s1: str, s2: str, x: int) -> int:
        diff = [i for i, (a, b) in enumerate(zip(s1, s2)) if a != b]
        m = len(diff)
        if m % 2 == 1:
            return -1
        if m == 0:
            return 0
        INF = float('inf')
        cur = [[INF, INF] for _ in range(m + 1)]
        cur[0][0] = 0
        for i in range(m):
            nxt = [[INF, INF] for _ in range(m + 1)]
            for k in range(i + 1):
                for b in range(2):
                    val = cur[k][b]
                    if val == INF:
                        continue
                    nxt[k + 1][1] = min(nxt[k + 1][1], val)
                    if k >= 1 and (b == 0 or k >= 2):
                        nxt[k - 1][0] = min(nxt[k - 1][0], val + x)
                    if b == 1 and i >= 1:
                        nxt[k - 1][0] = min(nxt[k - 1][0], val + min(x, diff[i] - diff[i - 1]))
            cur = nxt
        ans = INF
        for k in range(m + 1):
            for b in range(2):
                if cur[k][b] != INF:
                    ans = min(ans, cur[k][b] + (k // 2) * x)
        return ans
