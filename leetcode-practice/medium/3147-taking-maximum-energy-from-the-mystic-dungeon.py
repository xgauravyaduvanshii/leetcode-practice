# LeetCode 3147. Taking Maximum Energy From the Mystic Dungeon — Medium
# https://leetcode.com/problems/taking-maximum-energy-from-the-mystic-dungeon/
# Submission 2206733556 — Accepted, Python3
#
# My thinking: starting at i, the walk is forced — i, i + k, i
# + 2k, ... — so the energy of a start is just the suffix sum
# along its k-step chain. Walk backwards: dp[i] = energy[i] +
# dp[i + k] (or 0 past the end), and the answer is the largest
# dp value, since we may start anywhere (including a negative
# chain, if every chain is negative).

from typing import List


class Solution:
    def maximumEnergy(self, energy: List[int], k: int) -> int:
        n = len(energy)
        dp = [0] * n
        ans = -10**18
        for i in range(n - 1, -1, -1):
            dp[i] = energy[i] + (dp[i + k] if i + k < n else 0)
            if dp[i] > ans:
                ans = dp[i]
        return ans
