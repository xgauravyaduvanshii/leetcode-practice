# LeetCode 3693. Climbing Stairs II — Medium
# https://leetcode.com/problems/climbing-stairs-ii/
# Submission 2208157838 — Accepted, Python3 (1005/1005)
#
# My thinking: this is a shortest-path problem on a line,
# so I use dynamic programming. Let dp[j] be the cheapest
# cost to reach step j; dp[0] is 0. To reach step j I must
# come from step i in {j - 3, j - 2, j - 1} (clamped to
# 0 and above), paying costs[j - 1] — the cost of step j,
# since costs is 1-indexed — plus the jump penalty
# (j - i)^2. So dp[j] = costs[j - 1] + min(dp[i] +
# (j - i)^2) over those i, and the answer is dp[n].
# O(n) time, O(n) extra space.
class Solution:
    def climbStairs(self, n: int, costs: List[int]) -> int:
        dp = [0] * (n + 1)
        for j in range(1, n + 1):
            best = None
            for i in range(max(0, j - 3), j):
                cand = dp[i] + (j - i) ** 2
                if best is None or cand < best:
                    best = cand
            dp[j] = costs[j - 1] + best
        return dp[n]
