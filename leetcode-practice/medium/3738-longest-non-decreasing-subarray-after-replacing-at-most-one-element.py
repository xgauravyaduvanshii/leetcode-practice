# LeetCode 3738. Longest Non-Decreasing Subarray After Replacing at Most One Element — Medium
# https://leetcode.com/problems/longest-non-decreasing-subarray-after-replacing-at-most-one-element/
# Submission 2208281280 — Accepted, Python3 (579/579)
#
# My thinking: pref[i] is the length of the longest
# non-decreasing run ending at i and suff[i] the longest
# run starting at i, both built in one pass each. The
# best answer with no replacement is the longest run.
# Otherwise I try replacing each position i: the run
# ending just before it (pref[i - 1]) and the run
# starting just after it (suff[i + 1]) can be joined
# through i when nums[i - 1] <= nums[i + 1], because
# then some value between them fits at i; when they
# cannot be joined I can still extend one side by one.
# The longest of those candidates is the answer.
class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        n = len(nums)
        if n <= 2:
            return n
        pref = [1] * n
        for i in range(1, n):
            if nums[i] >= nums[i - 1]:
                pref[i] = pref[i - 1] + 1
        suff = [1] * n
        for i in range(n - 2, -1, -1):
            if nums[i] <= nums[i + 1]:
                suff[i] = suff[i + 1] + 1
        ans = max(pref)
        for i in range(n):
            left = pref[i - 1] if i > 0 else 0
            right = suff[i + 1] if i < n - 1 else 0
            if left and right:
                if nums[i - 1] <= nums[i + 1]:
                    ans = max(ans, left + 1 + right)
                else:
                    ans = max(ans, left + 1, right + 1)
            elif left:
                ans = max(ans, left + 1)
            elif right:
                ans = max(ans, right + 1)
            else:
                ans = max(ans, 1)
        return ans
