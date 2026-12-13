# LeetCode 2952. Minimum Number of Coins to be Added — Medium
# https://leetcode.com/problems/minimum-number-of-coins-to-be-added/
# Submission 2206131528 — Accepted, Python3
#
# My thinking: the classic patching-array greedy. Keep `miss`, the
# smallest value I cannot yet make. If the next coin is at most
# miss, it extends the reachable range to miss + coin; otherwise no
# coin can cover miss, so I add a coin of value miss (doubling the
# reachable range) and count one.
class Solution:
    def minimumAddedCoins(self, coins: List[int], target: int) -> int:
        coins.sort()
        miss = 1
        ans = 0
        i = 0
        while miss <= target:
            if i < len(coins) and coins[i] <= miss:
                miss += coins[i]
                i += 1
            else:
                ans += 1
                miss *= 2
        return ans
