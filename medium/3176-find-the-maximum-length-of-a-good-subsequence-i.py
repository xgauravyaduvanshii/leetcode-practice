# LeetCode 3176. Find the Maximum Length of a Good Subsequence I — Medium
# https://leetcode.com/problems/find-the-maximum-length-of-a-good-subsequence-i/
# Submission 2206751569 — Accepted, Python3
#
# My thinking: a subsequence is good when it has at most k
# "changes" — adjacent elements that differ. DP over the number
# of changes used: dp[t][x] is the best length of a good
# subsequence with t changes ending in value x. Extending with
# x either continues an x-ending subsequence (no new change) or
# starts from the best (t - 1)-change subsequence ending in a
# different value (one new change) — tracked with the best and
# second-best ending values per t, so the "different value"
# lookup is O(1).

from typing import List


class Solution:
    def maximumLength(self, nums: List[int], k: int) -> int:
        dp = [dict() for _ in range(k + 1)]
        best = [(-1, 0) for _ in range(k + 1)]
        second = [0] * (k + 1)
        ans = 0
        for x in nums:
            new = [0] * (k + 1)
            for t in range(k + 1):
                cand = dp[t].get(x, 0) + 1
                if t > 0:
                    if best[t - 1][0] != x:
                        cand = max(cand, best[t - 1][1] + 1)
                    else:
                        cand = max(cand, second[t - 1] + 1)
                new[t] = cand
            for t in range(k + 1):
                if new[t] > dp[t].get(x, 0):
                    dp[t][x] = new[t]
                    if best[t][0] == x:
                        best[t] = (x, new[t])
                    elif new[t] > best[t][1]:
                        second[t] = best[t][1]
                        best[t] = (x, new[t])
                    elif new[t] > second[t]:
                        second[t] = new[t]
                ans = max(ans, new[t])
        return ans
