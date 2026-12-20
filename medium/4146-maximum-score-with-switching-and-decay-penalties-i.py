# LeetCode 4146. Maximum Score With Switching and Decay Penalties I — Medium
# https://leetcode.com/problems/maximum-score-with-switching-and-decay-penalties-i/
# Submission 2220843060 — Accepted, Python3
#
# My thinking: the stay penalty depends on how long I have
# already been in the state, so my DP state is (state, current
# run length). Switching starts a fresh run of length 1 from
# the best score in either other state minus the transition
# cost; staying extends the run and pays decay times the
# previous run length.


class Solution:
    def maxScore(self, events: list[list[int]], transitionCost: list[list[int]], decay: list[int]) -> int:
        n = len(events)
        neg = -10**30
        dp = [[neg] * (n + 2) for _ in range(3)]
        for s in range(3):
            dp[s][1] = events[0][s]
        for i in range(1, n):
            best = [max(dp[s]) for s in range(3)]
            ndp = [[neg] * (n + 2) for _ in range(3)]
            for s in range(3):
                ndp[s][1] = events[i][s] + max(best[t] - transitionCost[t][s] for t in range(3) if t != s)
                for r in range(1, i + 1):
                    if dp[s][r] != neg:
                        ndp[s][r + 1] = dp[s][r] - decay[s] * r + events[i][s]
            dp = ndp
        return max(max(row) for row in dp)
