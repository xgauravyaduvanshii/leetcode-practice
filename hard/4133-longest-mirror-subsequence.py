# LeetCode 4133. Longest Mirror Subsequence — Hard
# https://leetcode.com/problems/longest-mirror-subsequence/
# Submission 2210404226 — Accepted, Python3 (794/794 testcases)
#
# My thinking: a mirror subsequence splits into a left half and a
# right half with equal sums, optionally with one middle element. For
# every split point I collect all (count, sum) pairs achievable from
# the prefix and from the suffix, then match pairs with the same count
# and sum: a match gives an even mirror of length 2*count, and
# allowing a middle element gives an odd mirror of length 2*count+1.
# The best over all split points is the answer.
class Solution:
    def longestMirrorSubsequence(self, nums: list[int]) -> int:
        n = len(nums)
        pref = [set() for _ in range(n + 1)]
        pref[0].add((0, 0))
        for i, x in enumerate(nums):
            pref[i + 1] = set(pref[i])
            for c, s in pref[i]:
                pref[i + 1].add((c + 1, s + x))
        suff = [set() for _ in range(n + 1)]
        suff[n].add((0, 0))
        for i in range(n - 1, -1, -1):
            suff[i] = set(suff[i + 1])
            for c, s in suff[i + 1]:
                suff[i].add((c + 1, s + nums[i]))
        ans = 1
        for b in range(n + 1):
            for c, s in pref[b] & suff[b]:
                ans = max(ans, 2 * c)
        for m in range(n):
            for c, s in pref[m] & suff[m + 1]:
                ans = max(ans, 2 * c + 1)
        return ans
