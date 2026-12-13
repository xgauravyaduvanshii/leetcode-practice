# LeetCode 3578. Count Partitions With Max-Min Difference at Most K — Medium
# https://leetcode.com/problems/count-partitions-with-max-min-difference-at-most-k/
# Submission 2207834829 — Accepted, Python3 (878/878)
#
# My thinking: dp[i] counts the partitions of the first i numbers.
# A segment ending at i-1 can start at any j whose window
# nums[j..i-1] has max - min <= k. I slide that window with two
# monotone deques (one keeping the max, one the min) and keep prefix
# sums of dp, so each dp[i] is one range sum: pref[i] - pref[left].
# Everything is mod 1e9+7. O(n) time, O(n) space.
from collections import deque
from typing import List


class Solution:
    def countPartitions(self, nums: List[int], k: int) -> int:
        MOD = 10 ** 9 + 7
        n = len(nums)
        dp = [0] * (n + 1)
        dp[0] = 1
        pref = [0] * (n + 2)  # pref[i] = dp[0] + ... + dp[i-1]
        pref[1] = 1
        max_d = deque()  # decreasing values, front is the window max
        min_d = deque()  # increasing values, front is the window min
        left = 0
        for i in range(1, n + 1):
            v = nums[i - 1]
            while max_d and nums[max_d[-1]] <= v:
                max_d.pop()
            max_d.append(i - 1)
            while min_d and nums[min_d[-1]] >= v:
                min_d.pop()
            min_d.append(i - 1)
            while nums[max_d[0]] - nums[min_d[0]] > k:
                if max_d[0] == left:
                    max_d.popleft()
                if min_d[0] == left:
                    min_d.popleft()
                left += 1
            dp[i] = (pref[i] - pref[left]) % MOD
            pref[i + 1] = (pref[i] + dp[i]) % MOD
        return dp[n]
