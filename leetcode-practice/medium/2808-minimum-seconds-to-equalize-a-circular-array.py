# LeetCode 2808. Minimum Seconds to Equalize a Circular Array — Medium
# https://leetcode.com/problems/minimum-seconds-to-equalize-a-circular-array/
# Submission 2205304721 — Accepted, Python3
#
# My thinking: pick the value to equalize to. A value spreads
# to its neighbours one step per second, so the time it needs
# is half the widest gap between its consecutive occurrences
# (going around the circle) — the middle of the gap is
# reached from both sides at once. Take the smallest such
# time over all distinct values.
class Solution:
    def minimumSeconds(self, nums: list[int]) -> int:
        n = len(nums)
        pos = {}
        for i, v in enumerate(nums):
            pos.setdefault(v, []).append(i)
        ans = n
        for idxs in pos.values():
            worst = 0
            for a, b in zip(idxs, idxs[1:] + [idxs[0] + n]):
                worst = max(worst, b - a)
            ans = min(ans, worst // 2)
        return ans
