# LeetCode 3524. Find X Value of Array I — Medium
# https://leetcode.com/problems/find-x-value-of-array-i/
# Submission 2207671326 — Accepted, Python3 (782/782)
#
# My thinking: removing a non-overlapping prefix and suffix leaves
# exactly one contiguous subarray, and every subarray comes from
# exactly one such removal, so the task is just counting subarrays by
# their product modulo k. Keep dp[r] = how many subarrays ending at the
# previous element have product congruent to r mod k. Extending those
# subarrays by the new element x multiplies every residue by x % k,
# and the single-element subarray [x] adds one more to residue x % k.
# Add the ending-here counts into the answer as we go; k is at most 5,
# so the O(n * k) scan is cheap.
class Solution:
    def resultArray(self, nums: List[int], k: int) -> List[int]:
        res = [0] * k
        dp = [0] * k
        for x in nums:
            a = x % k
            ndp = [0] * k
            for r in range(k):
                if dp[r]:
                    ndp[(r * a) % k] += dp[r]
            ndp[a] += 1
            dp = ndp
            for r in range(k):
                res[r] += dp[r]
        return res
