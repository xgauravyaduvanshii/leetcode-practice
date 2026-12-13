# LeetCode 3654. Minimum Sum After Divisible Sum Deletions — Medium
# https://leetcode.com/problems/minimum-sum-after-divisible-sum-deletions/
# Submission 2208040765 — Accepted, Python3 (844/844)
#
# My thinking: deletions happen on the original array, and
# after a deletion the remaining elements close the gap, so a
# deletion always removes a contiguous block of what is left —
# which is a contiguous block of the original array. A subarray
# has a sum divisible by k exactly when its two bounding prefix
# sums share the same remainder mod k. Let dp[i] be the minimum
# remaining sum after the first i elements. Either element i-1
# survives (dp[i-1] + nums[i-1]) or some subarray j..i-1 with
# a divisible sum is deleted, leaving dp[j] — and the best such
# j is the smallest dp[j] seen so far whose prefix remainder
# matches pref[i] mod k. I keep that best value per remainder
# in a dict, updating it only after dp[i] is computed (so the
# empty subarray is never used). Values are 64-bit because
# n * nums[i] can reach 10^11. O(n) time, O(k) extra space.
class Solution:
    def minArraySum(self, nums: List[int], k: int) -> int:
        best = {0: 0}
        pref = 0
        dp_prev = 0
        for x in nums:
            pref += x
            r = pref % k
            dp = dp_prev + x
            if r in best:
                dp = min(dp, best[r])
            if r not in best or dp < best[r]:
                best[r] = dp
            dp_prev = dp
        return dp_prev
